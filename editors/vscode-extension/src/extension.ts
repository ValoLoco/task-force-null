// TFN VS Code Extension - Main Entry Point
import * as vscode from 'vscode';
import { TFNClient } from './tfnClient';
import { TOCDashboardProvider } from './tocDashboard';
import { MissionsTreeProvider } from './missionsTree';
import { SquadsTreeProvider } from './squadsTree';
import { ArmoryTreeProvider } from './armoryTree';
import { StatusBarManager } from './statusBar';
import { AARViewer } from './aarViewer';
import { MissionEditor } from './missionEditor';

export let tfnClient: TFNClient;
export let statusBarManager: StatusBarManager;
export let aaRViewer: AARViewer;
export let missionEditor: MissionEditor;

export async function activate(context: vscode.ExtensionContext) {
    console.log('Task Force Null extension activating...');

    // Initialize TFN client
    tfnClient = new TFNClient(context);
    await tfnClient.initialize();

    // Initialize UI components
    statusBarManager = new StatusBarManager(tfnClient);
    aaRViewer = new AARViewer(context, tfnClient);
    missionEditor = new MissionEditor(context, tfnClient);

    // Register tree data providers
    const tocDashboard = new TOCDashboardProvider(context, tfnClient);
    const missionsTree = new MissionsTreeProvider(tfnClient);
    const squadsTree = new SquadsTreeProvider(tfnClient);
    const armoryTree = new ArmoryTreeProvider(tfnClient);

    vscode.window.registerWebviewViewProvider('tfn.tocDashboard', tocDashboard);
    vscode.window.registerTreeDataProvider('tfn.missions', missionsTree);
    vscode.window.registerTreeDataProvider('tfn.squads', squadsTree);
    vscode.window.registerTreeDataProvider('tfn.armory', armoryTree);

    // Register commands
    const commands = [
        vscode.commands.registerCommand('tfn.deploySquad', () => deploySquadCommand(tfnClient)),
        vscode.commands.registerCommand('tfn.openTOC', () => vscode.commands.executeCommand('workbench.view.extension.tfn-explorer')),
        vscode.commands.registerCommand('tfn.searchArmory', () => searchArmoryCommand(tfnClient)),
        vscode.commands.registerCommand('tfn.viewMission', () => viewMissionCommand(tfnClient)),
        vscode.commands.registerCommand('tfn.showAAR', () => aaRViewer.show()),
        vscode.commands.registerCommand('tfn.missionStatus', () => missionStatusCommand(tfnClient)),
        vscode.commands.registerCommand('tfn.configure', () => configureCommand(context)),
        vscode.commands.registerCommand('tfn.refreshAll', () => refreshAll(missionsTree, squadsTree, armoryTree)),
    ];

    commands.forEach(cmd => context.subscriptions.push(cmd));

    // Register status bar
    context.subscriptions.push(statusBarManager);

    // Register AAR viewer
    context.subscriptions.push(aaRViewer);

    // Register mission editor
    context.subscriptions.push(missionEditor);

    // Auto-refresh
    const config = vscode.workspace.getConfiguration('tfn');
    const interval = config.get<number>('autoRefreshInterval', 30) * 1000;
    const refreshTimer = setInterval(() => {
        missionsTree.refresh();
        squadsTree.refresh();
        armoryTree.refresh();
        statusBarManager.update();
    }, interval);

    context.subscriptions.push({ dispose: () => clearInterval(refreshTimer) });

    // Initial refresh
    await tfnClient.refresh();
    statusBarManager.update();

    console.log('Task Force Null extension activated');
}

export function deactivate() {
    console.log('Task Force Null extension deactivating...');
}

async function deploySquadCommand(client: TFNClient) {
    const mission = await vscode.window.showInputBox({
        prompt: 'Enter mission name or objective',
        placeHolder: 'e.g., "Build REST API with authentication"',
        ignoreFocusOut: true
    });

    if (!mission) return;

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
        } else {
            vscode.window.showErrorMessage(`Deploy failed: ${result.error}`);
        }
    });
}

async function searchArmoryCommand(client: TFNClient) {
    const query = await vscode.window.showInputBox({
        prompt: 'Search TFN Armory',
        placeHolder: 'e.g., "python debugging", "react frontend"',
        ignoreFocusOut: true
    });

    if (!query) return;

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

async function viewMissionCommand(client: TFNClient) {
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

async function missionStatusCommand(client: TFNClient) {
    const status = await client.tocStatus();
    const doc = await vscode.workspace.openTextDocument({
        content: status,
        language: 'markdown'
    });
    await vscode.window.showTextDocument(doc, { preview: false });
}

async function configureCommand(context: vscode.ExtensionContext) {
    await vscode.commands.executeCommand('workbench.action.openSettings', 'tfn');
}

async function refreshAll(...providers: Array<{ refresh: () => void }>) {
    providers.forEach(p => p.refresh());
    vscode.window.showInformationMessage('TFN data refreshed');
}