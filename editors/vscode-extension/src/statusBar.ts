// Status Bar Manager
import * as vscode from 'vscode';
import { TFNClient } from './tfnClient';

export class StatusBarManager implements vscode.Disposable {
    private _statusBarItem: vscode.StatusBarItem;
    private _client: TFNClient;
    private _refreshTimer?: NodeJS.Timeout;

    constructor(client: TFNClient) {
        this._client = client;
        this._statusBarItem = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Right, 100);
        this._statusBarItem.command = 'tfn.openTOC';
        this._statusBarItem.tooltip = 'Click to open TFN TOC Dashboard';
        this.update();
    }

    get statusBarItem(): vscode.StatusBarItem {
        return this._statusBarItem;
    }

    update(): void {
        const config = vscode.workspace.getConfiguration('tfn');
        if (!config.get<boolean>('showStatusBar', true)) {
            this._statusBarItem.hide();
            return;
        }

        if (!this._client.isReady()) {
            this._statusBarItem.text = '$(alert) TFN: Not Configured';
            this._statusBarItem.color = new vscode.ThemeColor('statusBarItem.errorBackground');
            this._statusBarItem.show();
            return;
        }

        if (this._client.isCloudMode()) {
            this._statusBarItem.text = '$(cloud) TFN: Cloud';
            this._statusBarItem.color = undefined;
            this._statusBarItem.show();
            return;
        }

        this._statusBarItem.text = '$(rocket) TFN: Ready';
        this._statusBarItem.color = undefined;
        this._statusBarItem.show();
    }

    async updateWithMission(missionSlug?: string, squadHealth?: string): Promise<void> {
        const config = vscode.workspace.getConfiguration('tfn');
        if (!config.get<boolean>('showStatusBar', true)) {
            this._statusBarItem.hide();
            return;
        }

        if (missionSlug) {
            this._statusBarItem.text = `$(rocket) TFN: ${missionSlug}`;
            if (squadHealth) {
                this._statusBarItem.tooltip = `Mission: ${missionSlug}\nSquad Health: ${squadHealth}\nClick for TOC Dashboard`;
            }
        }
        this._statusBarItem.show();
    }

    showSyncing(): void {
        this._statusBarItem.text = '$(sync~spin) TFN: Syncing...';
        this._statusBarItem.show();
    }

    showError(message: string): void {
        this._statusBarItem.text = `$(error) TFN: Error`;
        this._statusBarItem.tooltip = message;
        this._statusBarItem.color = new vscode.ThemeColor('statusBarItem.errorBackground');
        this._statusBarItem.show();
    }

    dispose(): void {
        this._statusBarItem.dispose();
        if (this._refreshTimer) {
            clearInterval(this._refreshTimer);
        }
    }
}