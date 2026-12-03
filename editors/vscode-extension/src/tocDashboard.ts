// TOC Dashboard Webview Provider
import * as vscode from 'vscode';
import { TFNClient, Mission, Squad } from './tfnClient';

export class TOCDashboardProvider implements vscode.WebviewViewProvider {
    public static readonly viewType = 'tfn.tocDashboard';
    private _view?: vscode.WebviewView;
    private _client: TFNClient;
    private _context: vscode.ExtensionContext;
    private _refreshTimer?: NodeJS.Timeout;

    constructor(context: vscode.ExtensionContext, client: TFNClient) {
        this._context = context;
        this._client = client;
    }

    public resolveWebviewView(
        webviewView: vscode.WebviewView,
        context: vscode.WebviewViewResolveContext,
        _token: vscode.CancellationToken
    ) {
        this._view = webviewView;

        webviewView.webview.options = {
            enableScripts: true,
            localResourceRoots: [
                vscode.Uri.joinPath(this._context.extensionUri, 'assets')
            ]
        };

        webviewView.webview.html = this._getHtmlForWebview(webviewView.webview);

        webviewView.onDidChangeVisibility(() => {
            if (webviewView.visible) {
                this.refresh();
                this._startAutoRefresh();
            } else {
                this._stopAutoRefresh();
            }
        });

        webviewView.webview.onDidReceiveMessage(async (message) => {
            switch (message.command) {
                case 'refresh':
                    await this.refresh();
                    break;
                case 'deploy':
                    await this._handleDeploy(message.mission);
                    break;
                case 'viewMission':
                    await this._handleViewMission(message.slug);
                    break;
                case 'viewAAR':
                    await this._handleViewAAR(message.slug);
                    break;
                case 'killSquad':
                    await this._handleKillSquad(message.squadId);
                    break;
            }
        });

        this.refresh();
        this._startAutoRefresh();
    }

    private _startAutoRefresh() {
        const config = vscode.workspace.getConfiguration('tfn');
        const interval = config.get<number>('autoRefreshInterval', 30) * 1000;
        this._refreshTimer = setInterval(() => this.refresh(), interval);
    }

    private _stopAutoRefresh() {
        if (this._refreshTimer) {
            clearInterval(this._refreshTimer);
            this._refreshTimer = undefined;
        }
    }

    public async refresh() {
        if (!this._view) return;

        try {
            const [missions, tocStatus] = await Promise.all([
                this._client.listMissions(),
                this._client.tocStatus()
            ]);

            this._view.webview.postMessage({
                command: 'update',
                missions,
                tocStatus,
                ready: this._client.isReady(),
                cloudMode: this._client.isCloudMode()
            });
        } catch (error: any) {
            this._view.webview.postMessage({
                command: 'error',
                message: error.message
            });
        }
    }

    private async _handleDeploy(mission: string) {
        const args = await vscode.window.showInputBox({
            prompt: 'Additional arguments (optional)',
            placeHolder: '--squad-size 4 --priority high'
        });

        await vscode.window.withProgress({
            location: vscode.ProgressLocation.Notification,
            title: `Deploying squad for: ${mission}`,
            cancellable: false
        }, async () => {
            const result = await this._client.deploy(mission, args ? args.split(' ') : []);
            if (result.success) {
                vscode.window.showInformationMessage(`Squad deployed: ${result.missionId}`);
                this.refresh();
            } else {
                vscode.window.showErrorMessage(`Deploy failed: ${result.error}`);
            }
        });
    }

    private async _handleViewMission(slug: string) {
        const missions = await this._client.listMissions();
        const mission = missions.find(m => m.slug === slug);
        if (mission) {
            const doc = await vscode.workspace.openTextDocument({
                content: JSON.stringify(mission, null, 2),
                language: 'json'
            });
            await vscode.window.showTextDocument(doc);
        }
    }

    private async _handleViewAAR(slug: string) {
        const aarPath = vscode.Uri.joinPath(vscode.workspace.workspaceFolders?.[0]?.uri || vscode.Uri.file('/'), '.tfn', 'aars', `${slug}.md`);
        try {
            const doc = await vscode.workspace.openTextDocument(aarPath);
            await vscode.window.showTextDocument(doc);
        } catch {
            vscode.window.showInformationMessage(`AAR not found for mission: ${slug}`);
        }
    }

    private async _handleKillSquad(squadId: string) {
        const confirm = await vscode.window.showWarningMessage(
            `Kill squad ${squadId}?`,
            { modal: true },
            'Yes, Kill'
        );
        if (confirm === 'Yes, Kill') {
            // TODO: Implement squad kill via tfn CLI
            vscode.window.showInformationMessage(`Squad ${squadId} termination requested`);
            this.refresh();
        }
    }

    private _getHtmlForWebview(webview: vscode.Webview): string {
        const styleUri = webview.asWebviewUri(vscode.Uri.joinPath(this._context.extensionUri, 'assets', 'dashboard.css'));
        const scriptUri = webview.asWebviewUri(vscode.Uri.joinPath(this._context.extensionUri, 'assets', 'dashboard.js'));
        const nonce = getNonce();

        return `<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src ${webview.cspSource} 'unsafe-inline'; script-src 'nonce-${nonce}';">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="${styleUri}" rel="stylesheet">
    <title>TFN TOC Dashboard</title>
</head>
<body>
    <div class="dashboard">
        <header class="dashboard-header">
            <div class="header-left">
                <h1>🎯 Task Force Null</h1>
                <span class="status-indicator" id="statusIndicator"></span>
            </div>
            <div class="header-right">
                <button id="refreshBtn" class="btn btn-secondary" title="Refresh">⟳</button>
                <button id="deployBtn" class="btn btn-primary" title="Deploy Squad">+ Deploy</button>
            </div>
        </header>

        <div class="dashboard-content">
            <section class="panel missions-panel">
                <h2>📋 Missions</h2>
                <div id="missionsList" class="list-container"></div>
            </section>

            <section class="panel squads-panel">
                <h2>👥 Active Squads</h2>
                <div id="squadsList" class="list-container"></div>
            </section>

            <section class="panel toc-panel">
                <h2>📊 TOC Status</h2>
                <pre id="tocStatus" class="toc-output"></pre>
            </section>
        </div>

        <div id="deployModal" class="modal hidden">
            <div class="modal-content">
                <h3>Deploy New Squad</h3>
                <input type="text" id="deployMission" placeholder="Mission name or objective" />
                <input type="text" id="deployArgs" placeholder="Arguments (optional)" />
                <div class="modal-actions">
                    <button class="btn btn-secondary" id="cancelDeploy">Cancel</button>
                    <button class="btn btn-primary" id="confirmDeploy">Deploy</button>
                </div>
            </div>
        </div>
    </div>
    <script nonce="${nonce}" src="${scriptUri}"></script>
</body>
</html>`;
    }
}

function getNonce(): string {
    let text = '';
    const possible = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
    for (let i = 0; i < 32; i++) {
        text += possible.charAt(Math.floor(Math.random() * possible.length));
    }
    return text;
}