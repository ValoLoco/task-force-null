"use strict";
var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    var desc = Object.getOwnPropertyDescriptor(m, k);
    if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
      desc = { enumerable: true, get: function() { return m[k]; } };
    }
    Object.defineProperty(o, k2, desc);
}) : (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    o[k2] = m[k];
}));
var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (function(o, v) {
    Object.defineProperty(o, "default", { enumerable: true, value: v });
}) : function(o, v) {
    o["default"] = v;
});
var __importStar = (this && this.__importStar) || (function () {
    var ownKeys = function(o) {
        ownKeys = Object.getOwnPropertyNames || function (o) {
            var ar = [];
            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
            return ar;
        };
        return ownKeys(o);
    };
    return function (mod) {
        if (mod && mod.__esModule) return mod;
        var result = {};
        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
        __setModuleDefault(result, mod);
        return result;
    };
})();
Object.defineProperty(exports, "__esModule", { value: true });
exports.TFNClient = void 0;
// TFN Client - Handles communication with tfn binary or cloud API
const vscode = __importStar(require("vscode"));
const child_process_1 = require("child_process");
const util_1 = require("util");
const path = __importStar(require("path"));
const fs = __importStar(require("fs"));
const execFileAsync = (0, util_1.promisify)(child_process_1.execFile);
class TFNClient {
    constructor(context) {
        this.binaryPath = '';
        this.cloudMode = false;
        this.cloudToken = '';
        this.cloudBaseUrl = 'https://api.taskforcenull.dev/v1';
        this.context = context;
        this.loadConfig();
    }
    loadConfig() {
        const config = vscode.workspace.getConfiguration('tfn');
        this.binaryPath = config.get('binaryPath', '');
        this.cloudMode = config.get('cloudMode', false);
        this.cloudToken = config.get('cloudToken', '');
    }
    async initialize() {
        if (!this.cloudMode) {
            this.binaryPath = await this.findBinary();
        }
        this.loadConfig();
    }
    async findBinary() {
        // 1. Check configured path
        if (this.binaryPath && fs.existsSync(this.binaryPath)) {
            try {
                await this.runBinary(['version']);
                return this.binaryPath;
            }
            catch { }
        }
        // 2. Check PATH
        const pathEnv = process.env.PATH || '';
        for (const dir of pathEnv.split(path.delimiter)) {
            const candidate = path.join(dir, 'tfn');
            if (fs.existsSync(candidate)) {
                try {
                    await this.runBinary(['version'], candidate);
                    return candidate;
                }
                catch { }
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
                }
                catch { }
            }
        }
        return '';
    }
    async runBinary(args, binaryPath) {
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
        }
        catch (error) {
            throw new Error(error.message || String(error));
        }
    }
    async runCloudApi(endpoint, method, body) {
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
    async deploy(mission, args) {
        if (this.cloudMode) {
            return this.runCloudApi('/missions/deploy', 'POST', { mission, args });
        }
        return this.runBinary(['deploy', mission, ...args]).then(output => ({
            success: true,
            data: output,
            missionId: this.extractMissionId(output)
        })).catch(error => ({ success: false, error: error.message }));
    }
    async missionAdd(slug, objective) {
        if (this.cloudMode) {
            return this.runCloudApi('/missions', 'POST', { slug, objective });
        }
        return this.runBinary(['mission', 'add', slug, objective]).then(output => ({
            success: true,
            data: output
        })).catch(error => ({ success: false, error: error.message }));
    }
    async listMissions() {
        if (this.cloudMode) {
            return this.runCloudApi('/missions', 'GET');
        }
        const output = await this.runBinary(['mission', 'list', '--json']);
        try {
            return JSON.parse(output);
        }
        catch {
            return this.parseMissionList(output);
        }
    }
    parseMissionList(output) {
        const missions = [];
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
    async tocStatus(mission) {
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
    async armorySearch(query, tags = []) {
        if (this.cloudMode) {
            const params = new URLSearchParams({ q: query });
            if (tags.length)
                params.append('tags', tags.join(','));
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
        }
        catch {
            return this.parseArmorySearch(output);
        }
    }
    parseArmorySearch(output) {
        const items = [];
        const lines = output.split('\n');
        for (const line of lines) {
            const match = line.match(/^(\S+)\s+(\S+)\s+(.+)$/);
            if (match) {
                items.push({
                    name: match[1],
                    type: match[2],
                    description: match[3],
                    tags: []
                });
            }
        }
        return items;
    }
    async version() {
        if (this.cloudMode) {
            const data = await this.runCloudApi('/version', 'GET');
            return data.version || 'unknown';
        }
        return this.runBinary(['version']);
    }
    async doctor() {
        if (this.cloudMode) {
            return 'Cloud mode - no local doctor check';
        }
        return this.runBinary(['doctor']);
    }
    async cloudStatus() {
        if (this.cloudMode) {
            const data = await this.runCloudApi('/status', 'GET');
            return JSON.stringify(data, null, 2);
        }
        return this.runBinary(['cloud', 'status']);
    }
    async refresh() {
        this.loadConfig();
        if (!this.cloudMode) {
            this.binaryPath = await this.findBinary();
        }
    }
    getBinaryPath() {
        return this.binaryPath;
    }
    isCloudMode() {
        return this.cloudMode;
    }
    isReady() {
        return this.cloudMode || !!this.binaryPath;
    }
    extractMissionId(output) {
        const match = output.match(/mission[-\s]?id[:\s]+(\S+)/i);
        return match ? match[1] : undefined;
    }
}
exports.TFNClient = TFNClient;
//# sourceMappingURL=tfnClient.js.map