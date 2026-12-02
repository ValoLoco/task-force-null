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
exports.AARViewer = void 0;
// AAR Viewer - After Action Review viewer with syntax highlighting
const vscode = __importStar(require("vscode"));
class AARViewer {
    constructor(context, client) {
        this._disposables = [];
        this._context = context;
        this._client = client;
    }
    async show() {
        if (this._panel) {
            this._panel.reveal();
            return;
        }
        this._panel = vscode.window.createWebviewPanel('tfnAARViewer', 'TFN AAR Viewer', vscode.ViewColumn.One, {
            enableScripts: true,
            retainContextWhenHidden: true,
            localResourceRoots: [
                vscode.Uri.joinPath(this._context.extensionUri, 'assets')
            ]
        });
        this._panel.webview.html = this._getHtmlForWebview(this._panel.webview);
        this._panel.webview.onDidReceiveMessage(async (message) => {
            switch (message.command) {
                case 'loadAAR':
                    await this._loadAAR(message.missionSlug);
                    break;
                case 'listAARs':
                    await this._listAARs();
                    break;
            }
        }, undefined, this._disposables);
        this._panel.onDidDispose(() => {
            this._panel = undefined;
        }, null, this._disposables);
        await this._listAARs();
    }
    async _listAARs() {
        if (!this._panel)
            return;
        try {
            const missions = await this._client.listMissions();
            const aarPaths = await this._findAARFiles();
            this._panel.webview.postMessage({
                command: 'aarList',
                missions: missions.map(m => ({
                    slug: m.slug,
                    objective: m.objective,
                    status: m.status,
                    hasAAR: aarPaths.has(m.slug),
                    aarPath: aarPaths.get(m.slug)
                }))
            });
        }
        catch (error) {
            this._panel.webview.postMessage({
                command: 'error',
                message: error.message
            });
        }
    }
    async _findAARFiles() {
        const aarMap = new Map();
        const workspaceFolders = vscode.workspace.workspaceFolders;
        if (!workspaceFolders)
            return aarMap;
        for (const folder of workspaceFolders) {
            const aarDir = vscode.Uri.joinPath(folder.uri, '.tfn', 'aars');
            try {
                const files = await vscode.workspace.fs.readDirectory(aarDir);
                for (const [name, type] of files) {
                    if (type === vscode.FileType.File && name.endsWith('.md')) {
                        const slug = name.replace('.md', '');
                        aarMap.set(slug, aarDir.with({ path: aarDir.path + '/' + name }).fsPath);
                    }
                }
            }
            catch {
                // Directory doesn't exist
            }
        }
        return aarMap;
    }
    async _loadAAR(missionSlug) {
        if (!this._panel)
            return;
        try {
            const aarPaths = await this._findAARFiles();
            const aarPath = aarPaths.get(missionSlug);
            if (!aarPath) {
                this._panel.webview.postMessage({
                    command: 'aarContent',
                    missionSlug,
                    content: `# AAR Not Found\n\nNo After Action Review found for mission: **${missionSlug}**\n\nRun the mission to completion to generate an AAR.`,
                    exists: false
                });
                return;
            }
            const content = await vscode.workspace.fs.readFile(vscode.Uri.file(aarPath));
            const text = Buffer.from(content).toString('utf8');
            this._panel.webview.postMessage({
                command: 'aarContent',
                missionSlug,
                content: text,
                exists: true
            });
        }
        catch (error) {
            this._panel.webview.postMessage({
                command: 'error',
                message: error.message
            });
        }
    }
    _getHtmlForWebview(webview) {
        const styleUri = webview.asWebviewUri(vscode.Uri.joinPath(this._context.extensionUri, 'assets', 'aar.css'));
        const scriptUri = webview.asWebviewUri(vscode.Uri.joinPath(this._context.extensionUri, 'assets', 'aar.js'));
        const nonce = getNonce();
        return `<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src ${webview.cspSource} 'unsafe-inline'; script-src 'nonce-${nonce}';">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="${styleUri}" rel="stylesheet">
    <title>TFN AAR Viewer</title>
</head>
<body>
    <div class="aar-viewer">
        <header>
            <h1>📋 After Action Reviews</h1>
            <button id="refreshBtn" class="btn btn-secondary">⟳ Refresh</button>
        </header>
        
        <div class="aar-sidebar">
            <div id="aarList" class="list-container"></div>
        </div>
        
        <div class="aar-content">
            <div id="aarContent" class="markdown-body"></div>
        </div>
    </div>
    <script nonce="${nonce}" src="${scriptUri}"></script>
</body>
</html>`;
    }
    dispose() {
        this._disposables.forEach(d => d.dispose());
        this._panel?.dispose();
    }
}
exports.AARViewer = AARViewer;
function getNonce() {
    let text = '';
    const possible = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
    for (let i = 0; i < 32; i++) {
        text += possible.charAt(Math.floor(Math.random() * possible.length));
    }
    return text;
}
//# sourceMappingURL=aarViewer.js.map