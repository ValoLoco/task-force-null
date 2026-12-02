// TFN Client - Handles communication with tfn binary or cloud API
import * as vscode from 'vscode';
import { spawn, execFile } from 'child_process';
import { promisify } from 'util';
import * as path from 'path';
import * as fs from 'fs';

const execFileAsync = promisify(execFile);

export interface TFNResult<T = string> {
    success: boolean;
    data?: T;
    error?: string;
    missionId?: string;
}

export interface Mission {
    slug: string;
    objective: string;
    status: string;
    createdAt: string;
    squads?: Squad[];
}

export interface Squad {
    id: string;
    name: string;
    status: string;
    agents: Agent[];
    mission: string;
}

export interface Agent {
    id: string;
    name: string;
    role: string;
    status: string;
}

export interface ArmoryItem {
    name: string;
    type: 'skill' | 'repository' | 'agent' | 'template';
    description: string;
    tags: string[];
    repo?: string;
    path?: string;
}

export class TFNClient {
    private binaryPath: string = '';
    private cloudMode: boolean = false;
    private cloudToken: string = '';
    private cloudBaseUrl: string = 'https://api.taskforcenull.dev/v1';
    private context: vscode.ExtensionContext;

    constructor(context: vscode.ExtensionContext) {
        this.context = context;
        this.loadConfig();
    }

    private loadConfig() {
        const config = vscode.workspace.getConfiguration('tfn');
        this.binaryPath = config.get<string>('binaryPath', '');
        this.cloudMode = config.get<boolean>('cloudMode', false);
        this.cloudToken = config.get<string>('cloudToken', '');
    }

    async initialize(): Promise<void> {
        if (!this.cloudMode) {
            this.binaryPath = await this.findBinary();
        }
        this.loadConfig();
    }

    private async findBinary(): Promise<string> {
        // 1. Check configured path
        if (this.binaryPath && fs.existsSync(this.binaryPath)) {
            try {
                await this.runBinary(['version']);
                return this.binaryPath;
            } catch {}
        }

        // 2. Check PATH
        const pathEnv = process.env.PATH || '';
        for (const dir of pathEnv.split(path.delimiter)) {
            const candidate = path.join(dir, 'tfn');
            if (fs.existsSync(candidate)) {
                try {
                    await this.runBinary(['version'], candidate);
                    return candidate;
                } catch {}
            }
        }

        // 3. Check common locations
        const commonPaths = [
            path.join(this.context.extensionPath, '..', '..', 'dist', 'tfn'),
            path.join(process.env.HOME || '', '.local', 'bin', 'tfn'),
            '/usr/local/bin/tfn',
            '/opt/tfn/tfn',
            path.join(process.env.HOME || '', 'task-force-null', 'dist', 'tfn'),
        ];

        for (const candidate of commonPaths) {
            const resolved = path.resolve(candidate);
            if (fs.existsSync(resolved)) {
                try {
                    await this.runBinary(['version'], resolved);
                    return resolved;
                } catch {}
            }
        }

        return '';
    }

    private async runBinary(args: string[], binaryPath?: string): Promise<string> {
        const bin = binaryPath || this.binaryPath;
        if (!bin) {
            throw new Error('TFN binary not found');
        }

        try {
            const { stdout, stderr } = await execFileAsync(bin, args, {
                timeout: 60000,
                env: { ...process.env, TFN_NO_COLOR: '1' }
            });
            if (stderr && !stdout) {
                throw new Error(stderr);
            }
            return stdout.trim();
        } catch (error: any) {
            throw new Error(error.message || String(error));
        }
    }

    private async runCloudApi(endpoint: string, method: string, body?: any): Promise<any> {
        if (!this.cloudToken) {
            throw new Error('Cloud token not configured');
        }

        const response = await fetch(`${this.cloudBaseUrl}${endpoint}`, {
            method,
            headers: {
                'Authorization': `Bearer ${this.cloudToken}`,
                'Content-Type': 'application/json'
            },
            body: body ? JSON.stringify(body) : undefined
        });

        if (!response.ok) {
            const error = await response.text();
            throw new Error(`Cloud API error: ${response.status} ${error}`);
        }

        return response.json();
    }

    async deploy(mission: string, args: string[]): Promise<TFNResult> {
        if (this.cloudMode) {
            return this.runCloudApi('/missions/deploy', 'POST', { mission, args });
        }
        return this.runBinary(['deploy', mission, ...args]).then(output => ({
            success: true,
            data: output,
            missionId: this.extractMissionId(output)
        })).catch(error => ({ success: false, error: error.message }));
    }

    async missionAdd(slug: string, objective: string): Promise<TFNResult> {
        if (this.cloudMode) {
            return this.runCloudApi('/missions', 'POST', { slug, objective });
        }
        return this.runBinary(['mission', 'add', slug, objective]).then(output => ({
            success: true,
            data: output
        })).catch(error => ({ success: false, error: error.message }));
    }

    async listMissions(): Promise<Mission[]> {
        if (this.cloudMode) {
            return this.runCloudApi('/missions', 'GET');
        }
        const output = await this.runBinary(['mission', 'list', '--json']);
        try {
            return JSON.parse(output);
        } catch {
            return this.parseMissionList(output);
        }
    }

    private parseMissionList(output: string): Mission[] {
        const missions: Mission[] = [];
        const lines = output.split('\n');
        for (const line of lines) {
            const match = line.match(/^(\S+)\s+(\S+)\s+(.+)$/);
            if (match) {
                missions.push({
                    slug: match[1],
                    status: match[2],
                    objective: match[3],
                    createdAt: new Date().toISOString()
                });
            }
        }
        return missions;
    }

    async tocStatus(mission?: string): Promise<string> {
        if (this.cloudMode) {
            const params = mission ? `?mission=${mission}` : '';
            return this.runCloudApi(`/toc${params}`, 'GET');
        }
        const args = ['toc'];
        if (mission) {
            args.push('--mission', mission);
        }
        return this.runBinary(args);
    }

    async armorySearch(query: string, tags: string[] = []): Promise<ArmoryItem[]> {
        if (this.cloudMode) {
            const params = new URLSearchParams({ q: query });
            if (tags.length) params.append('tags', tags.join(','));
            return this.runCloudApi(`/armory/search?${params}`, 'GET');
        }
        const args = ['armory', 'search', query];
        if (tags.length) {
            args.push('--tags', tags.join(','));
        }
        args.push('--json');
        const output = await this.runBinary(args);
        try {
            return JSON.parse(output);
        } catch {
            return this.parseArmorySearch(output);
        }
    }

    private parseArmorySearch(output: string): ArmoryItem[] {
        const items: ArmoryItem[] = [];
        const lines = output.split('\n');
        for (const line of lines) {
            const match = line.match(/^(\S+)\s+(\S+)\s+(.+)$/);
            if (match) {
                items.push({
                    name: match[1],
                    type: match[2] as any,
                    description: match[3],
                    tags: []
                });
            }
        }
        return items;
    }

    async version(): Promise<string> {
        if (this.cloudMode) {
            const data = await this.runCloudApi('/version', 'GET');
            return data.version || 'unknown';
        }
        return this.runBinary(['version']);
    }

    async doctor(): Promise<string> {
        if (this.cloudMode) {
            return 'Cloud mode - no local doctor check';
        }
        return this.runBinary(['doctor']);
    }

    async cloudStatus(): Promise<string> {
        if (this.cloudMode) {
            const data = await this.runCloudApi('/status', 'GET');
            return JSON.stringify(data, null, 2);
        }
        return this.runBinary(['cloud', 'status']);
    }

    async refresh(): Promise<void> {
        this.loadConfig();
        if (!this.cloudMode) {
            this.binaryPath = await this.findBinary();
        }
    }

    getBinaryPath(): string {
        return this.binaryPath;
    }

    isCloudMode(): boolean {
        return this.cloudMode;
    }

    isReady(): boolean {
        return this.cloudMode || !!this.binaryPath;
    }

    private extractMissionId(output: string): string | undefined {
        const match = output.match(/mission[-\s]?id[:\s]+(\S+)/i);
        return match ? match[1] : undefined;
    }
}