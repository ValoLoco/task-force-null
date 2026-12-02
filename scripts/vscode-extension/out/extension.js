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
exports.activate = activate;
exports.deactivate = deactivate;
const vscode = __importStar(require("vscode"));
const child_process_1 = require("child_process");
const util_1 = require("util");
const execFileAsync = (0, util_1.promisify)(child_process_1.execFile);
function activate(context) {
    console.log('TFN Mission extension activated');
    // Output channel for TFN command logs
    const outputChannel = vscode.window.createOutputChannel('TFN Mission');
    context.subscriptions.push(outputChannel);
    outputChannel.appendLine('TFN Mission extension activated');
    // Get tfn path from config
    const getTfnPath = () => vscode.workspace.getConfiguration('tfn-mission').get('tfnPath') || 'tfn';
    const getMissionsDir = () => vscode.workspace.getConfiguration('tfn-mission').get('missionsDir') || '${workspaceFolder}/missions';
    // Helper to run tfn commands
    async function runTfn(args, cwd) {
        const tfnPath = getTfnPath();
        try {
            const { stdout, stderr } = await execFileAsync(tfnPath, args, { cwd: cwd || vscode.workspace.workspaceFolders?.[0]?.uri.fsPath });
            return { stdout, stderr };
        }
        catch (error) {
            return { stdout: error.stdout || '', stderr: error.stderr || error.message };
        }
    }
    // TFN: Open Mission
    const openMission = vscode.commands.registerCommand('tfn.mission.open', async () => {
        outputChannel.appendLine('TFN: opening mission...');
        const missionsDir = getMissionsDir().replace('${workspaceFolder}', vscode.workspace.workspaceFolders?.[0]?.uri.fsPath || '');
        const { stdout } = await runTfn(['mission', 'list'], missionsDir);
        if (!stdout.trim()) {
            vscode.window.showInformationMessage('No missions found. Run "TFN: Add Mission Package" first.');
            return;
        }
        const missions = stdout.trim().split('\n').map(line => line.trim()).filter(Boolean);
        const pick = await vscode.window.showQuickPick(missions, { placeHolder: 'Select mission to open' });
        if (pick) {
            const missionPath = `${missionsDir}/${pick}`;
            const doc = await vscode.workspace.openTextDocument(`${missionPath}/mission.yaml`);
            await vscode.window.showTextDocument(doc);
        }
    });
    // TFN: Add Mission Package
    const addMission = vscode.commands.registerCommand('tfn.mission.add', async () => {
        const pkgName = await vscode.window.showInputBox({
            placeHolder: 'Enter mission package name (e.g., @tfn/mission-api-integration)',
            prompt: 'Mission package to install'
        });
        if (!pkgName) {
            return;
        }
        await vscode.window.withProgress({
            location: vscode.ProgressLocation.Notification,
            title: `Installing ${pkgName}...`,
            cancellable: false
        }, async () => {
            const { stdout, stderr } = await runTfn(['mission', 'add', pkgName]);
            if (stderr && !stdout.includes('success')) {
                vscode.window.showErrorMessage(`Failed to add mission: ${stderr}`);
            }
            else {
                vscode.window.showInformationMessage(`Mission added: ${pkgName}`);
            }
        });
    });
    // TFN: Upgrade Mission Package
    const upgradeMission = vscode.commands.registerCommand('tfn.mission.upgrade', async () => {
        const { stdout } = await runTfn(['mission', 'list']);
        const missions = stdout.trim().split('\n').map(l => l.trim()).filter(Boolean);
        if (!missions.length) {
            vscode.window.showInformationMessage('No missions installed.');
            return;
        }
        const pick = await vscode.window.showQuickPick(missions, { placeHolder: 'Select mission to upgrade' });
        if (!pick) {
            return;
        }
        await vscode.window.withProgress({
            location: vscode.ProgressLocation.Notification,
            title: `Upgrading ${pick}...`,
            cancellable: false
        }, async () => {
            const { stdout, stderr } = await runTfn(['mission', 'upgrade', pick]);
            if (stderr && !stdout.includes('success')) {
                vscode.window.showErrorMessage(`Failed to upgrade: ${stderr}`);
            }
            else {
                vscode.window.showInformationMessage(`Mission upgraded: ${pick}`);
            }
        });
    });
    // TFN: List Missions (Outdated)
    const listMissions = vscode.commands.registerCommand('tfn.mission.list', async () => {
        const { stdout, stderr } = await runTfn(['mission', 'list', '--outdated']);
        if (stdout.trim()) {
            const doc = await vscode.workspace.openTextDocument({ content: stdout, language: 'text' });
            await vscode.window.showTextDocument(doc);
        }
        else {
            vscode.window.showInformationMessage('All missions up to date.');
        }
    });
    // TFN: Configure Mission Settings
    const configMission = vscode.commands.registerCommand('tfn.mission.config', async () => {
        await vscode.commands.executeCommand('workbench.action.openSettings', 'tfn-mission');
    });
    // Status bar item
    const statusBarItem = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Right, 100);
    statusBarItem.command = 'tfn.mission.open';
    statusBarItem.tooltip = 'Click to open TFN mission';
    statusBarItem.text = '$(rocket) TFN';
    statusBarItem.show();
    context.subscriptions.push(openMission, addMission, upgradeMission, listMissions, configMission, statusBarItem);
}
function deactivate() { }
//# sourceMappingURL=extension.js.map