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
exports.StatusBarManager = void 0;
// Status Bar Manager
const vscode = __importStar(require("vscode"));
class StatusBarManager {
    constructor(client) {
        this._client = client;
        this._statusBarItem = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Right, 100);
        this._statusBarItem.command = 'tfn.openTOC';
        this._statusBarItem.tooltip = 'Click to open TFN TOC Dashboard';
        this.update();
    }
    get statusBarItem() {
        return this._statusBarItem;
    }
    update() {
        const config = vscode.workspace.getConfiguration('tfn');
        if (!config.get('showStatusBar', true)) {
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
    async updateWithMission(missionSlug, squadHealth) {
        const config = vscode.workspace.getConfiguration('tfn');
        if (!config.get('showStatusBar', true)) {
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
    showSyncing() {
        this._statusBarItem.text = '$(sync~spin) TFN: Syncing...';
        this._statusBarItem.show();
    }
    showError(message) {
        this._statusBarItem.text = `$(error) TFN: Error`;
        this._statusBarItem.tooltip = message;
        this._statusBarItem.color = new vscode.ThemeColor('statusBarItem.errorBackground');
        this._statusBarItem.show();
    }
    dispose() {
        this._statusBarItem.dispose();
        if (this._refreshTimer) {
            clearInterval(this._refreshTimer);
        }
    }
}
exports.StatusBarManager = StatusBarManager;
//# sourceMappingURL=statusBar.js.map