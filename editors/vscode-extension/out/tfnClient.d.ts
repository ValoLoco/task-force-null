import * as vscode from 'vscode';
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
export declare class TFNClient {
    private binaryPath;
    private cloudMode;
    private cloudToken;
    private cloudBaseUrl;
    private context;
    constructor(context: vscode.ExtensionContext);
    private loadConfig;
    initialize(): Promise<void>;
    private findBinary;
    private runBinary;
    private runCloudApi;
    deploy(mission: string, args: string[]): Promise<TFNResult>;
    missionAdd(slug: string, objective: string): Promise<TFNResult>;
    listMissions(): Promise<Mission[]>;
    private parseMissionList;
    tocStatus(mission?: string): Promise<string>;
    armorySearch(query: string, tags?: string[]): Promise<ArmoryItem[]>;
    private parseArmorySearch;
    version(): Promise<string>;
    doctor(): Promise<string>;
    cloudStatus(): Promise<string>;
    refresh(): Promise<void>;
    getBinaryPath(): string;
    isCloudMode(): boolean;
    isReady(): boolean;
    private extractMissionId;
}
//# sourceMappingURL=tfnClient.d.ts.map