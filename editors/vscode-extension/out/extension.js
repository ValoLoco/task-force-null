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
exports.missionEditor = exports.aaRViewer = exports.statusBarManager = exports.tfnClient = void 0;
exports.activate = activate;
exports.deactivate = deactivate;
// TFN VS Code Extension - Main Entry Point
const vscode = __importStar(require("vscode"));
const tfnClient_1 = require("./tfnClient");
const tocDashboard_1 = require("./tocDashboard");
const missionsTree_1 = require("./missionsTree");
const squadsTree_1 = require("./squadsTree");
const armoryTree_1 = require("./armoryTree");
const statusBar_1 = require("./statusBar");
const aarViewer_1 = require("./aarViewer");
const missionEditor_1 = require("./missionEditor");
async function activate(context) {
    console.log('Task Force Null extension activating...');
    // Initialize TFN client
    exports.tfnClient = new tfnClient_1.TFNClient(context);
    await exports.tfnClient.initialize();
    // Initialize UI components
    exports.statusBarManager = new statusBar_1.StatusBarManager(exports.tfnClient);
    exports.aaRViewer = new aarViewer_1.AARViewer(context, exports.tfnClient);
    exports.missionEditor = new missionEditor_1.MissionEditor(context, exports.tfnClient);
    // Register tree data providers
    const tocDashboard = new tocDashboard_1.TOCDashboardProvider(context, exports.tfnClient);
    const missionsTree = new missionsTree_1.MissionsTreeProvider(exports.tfnClient);
    const squadsTree = new squadsTree_1.SquadsTreeProvider(exports.tfnClient);
    const armoryTree = new armoryTree_1.ArmoryTreeProvider(exports.tfnClient);
    vscode.window.registerWebviewViewProvider('tfn.tocDashboard', tocDashboard);
    vscode.window.registerTreeDataProvider('tfn.missions', missionsTree);
    vscode.window.registerTreeDataProvider('tfn.squads', squadsTree);
    vscode.window.registerTreeDataProvider('tfn.armory', armoryTree);
    // Register commands
    const commands = [
        vscode.commands.registerCommand('tfn.deploySquad', () => deploySquadCommand(exports.tfnClient)),
        vscode.commands.registerCommand('tfn.openTOC', () => vscode.commands.executeCommand('workbench.view.extension.tfn-explorer')),
        vscode.commands.registerCommand('tfn.searchArmory', () => searchArmoryCommand(exports.tfnClient)),
        vscode.commands.registerCommand('tfn.viewMission', () => viewMissionCommand(exports.tfnClient)),
        vscode.commands.registerCommand('tfn.showAAR', () => exports.aaRViewer.show()),
        vscode.commands.registerCommand('tfn.missionStatus', () => missionStatusCommand(exports.tfnClient)),
        vscode.commands.registerCommand('tfn.configure', () => configureCommand(context)),
        vscode.commands.registerCommand('tfn.refreshAll', () => refreshAll(missionsTree, squadsTree, armoryTree)),
    ];
    commands.forEach(cmd => context.subscriptions.push(cmd));
    // Register status bar
    context.subscriptions.push(exports.statusBarManager);
    // Register AAR viewer
    context.subscriptions.push(exports.aaRViewer);
    // Register mission editor
    context.subscriptions.push(exports.missionEditor);
    // Auto-refresh
    const config = vscode.workspace.getConfiguration('tfn');
    const interval = config.get('autoRefreshInterval', 30) * 1000;
    const refreshTimer = setInterval(() => {
        missionsTree.refresh();
        squadsTree.refresh();
        armoryTree.refresh();
        exports.statusBarManager.update();
    }, interval);
    context.subscriptions.push({ dispose: () => clearInterval(refreshTimer) });
    // Initial refresh
    await exports.tfnClient.refresh();
    exports.statusBarManager.update();
    console.log('Task Force Null extension activated');
}
function deactivate() {
    console.log('Task Force Null extension deactivating...');
}
async function deploySquadCommand(client) {
    const mission = await vscode.window.showInputBox({
        prompt: 'Enter mission name or objective',
        placeHolder: 'e.g., "Build REST API with authentication"',
        ignoreFocusOut: true
    });
    if (!mission)
        return;
    const args = await vscode.window.showInputBox({
        prompt: 'Additional arguments (optional)',
        placeHolder: '--squad-size 4 --priority high',
        ignoreFocusOut: true
    });
    await vscode.window.withProgress({
        location: vscode.ProgressLocation.Notification,
        title: `Deploying squad for: ${mission}`,
        cancellable: false
    }, async () => {
        const result = await client.deploy(mission, args ? args.split(' ') : []);
        if (result.success) {
            vscode.window.showInformationMessage(`Squad deployed: ${result.missionId}`);
        }
        else {
            vscode.window.showErrorMessage(`Deploy failed: ${result.error}`);
        }
    });
}
async function searchArmoryCommand(client) {
    const query = await vscode.window.showInputBox({
        prompt: 'Search TFN Armory',
        placeHolder: 'e.g., "python debugging", "react frontend"',
        ignoreFocusOut: true
    });
    if (!query)
        return;
    const tags = await vscode.window.showInputBox({
        prompt: 'Filter by tags (comma-separated, optional)',
        placeHolder: 'skill,repository,agent',
        ignoreFocusOut: true
    });
    const results = await client.armorySearch(query, tags ? tags.split(',').map(t => t.trim()) : []);
    if (results.length === 0) {
        vscode.window.showInformationMessage('No results found');
        return;
    }
    const items = results.map(r => ({
        label: r.name,
        description: r.type,
        detail: r.description,
        item: r
    }));
    const selected = await vscode.window.showQuickPick(items, {
        matchOnDescription: true,
        matchOnDetail: true,
        placeHolder: 'Select item to view details'
    });
    if (selected) {
        const doc = await vscode.workspace.openTextDocument({
            content: JSON.stringify(selected.item, null, 2),
            language: 'json'
        });
        await vscode.window.showTextDocument(doc);
    }
}
async function viewMissionCommand(client) {
    const missions = await client.listMissions();
    if (missions.length === 0) {
        vscode.window.showInformationMessage('No missions found');
        return;
    }
    const items = missions.map(m => ({
        label: m.slug,
        description: m.status,
        detail: m.objective,
        mission: m
    }));
    const selected = await vscode.window.showQuickPick(items, {
        matchOnDescription: true,
        matchOnDetail: true,
        placeHolder: 'Select mission to view'
    });
    if (selected) {
        const doc = await vscode.workspace.openTextDocument({
            content: JSON.stringify(selected.mission, null, 2),
            language: 'json'
        });
        await vscode.window.showTextDocument(doc);
    }
}
async function missionStatusCommand(client) {
    const status = await client.tocStatus();
    const doc = await vscode.workspace.openTextDocument({
        content: status,
        language: 'markdown'
    });
    await vscode.window.showTextDocument(doc, { preview: false });
}
async function configureCommand(context) {
    await vscode.commands.executeCommand('workbench.action.openSettings', 'tfn');
}
async function refreshAll(...providers) {
    providers.forEach(p => p.refresh());
    vscode.window.showInformationMessage('TFN data refreshed');
}
//# sourceMappingURL=extension.js.map