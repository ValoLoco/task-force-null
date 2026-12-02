import * as vscode from 'vscode';
import { TFNClient } from './tfnClient';
export declare class TOCDashboardProvider implements vscode.WebviewViewProvider {
    static readonly viewType = "tfn.tocDashboard";
    private _view?;
    private _client;
    private _context;
    private _refreshTimer?;
    constructor(context: vscode.ExtensionContext, client: TFNClient);
    resolveWebviewView(webviewView: vscode.WebviewView, context: vscode.WebviewViewResolveContext, _token: vscode.CancellationToken): void;
    private _startAutoRefresh;
    private _stopAutoRefresh;
    refresh(): Promise<void>;
    private _handleDeploy;
    private _handleViewMission;
    private _handleViewAAR;
    private _handleKillSquad;
    private _getHtmlForWebview;
}
//# sourceMappingURL=tocDashboard.d.ts.map