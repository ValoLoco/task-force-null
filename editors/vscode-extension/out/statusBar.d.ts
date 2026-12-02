import * as vscode from 'vscode';
import { TFNClient } from './tfnClient';
export declare class StatusBarManager implements vscode.Disposable {
    private _statusBarItem;
    private _client;
    private _refreshTimer?;
    constructor(client: TFNClient);
    get statusBarItem(): vscode.StatusBarItem;
    update(): void;
    updateWithMission(missionSlug?: string, squadHealth?: string): Promise<void>;
    showSyncing(): void;
    showError(message: string): void;
    dispose(): void;
}
//# sourceMappingURL=statusBar.d.ts.map