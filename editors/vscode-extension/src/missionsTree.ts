// Missions Tree Data Provider
import * as vscode from 'vscode';
import { TFNClient, Mission } from './tfnClient';

export class MissionsTreeProvider implements vscode.TreeDataProvider<MissionItem> {
    private _onDidChangeTreeData: vscode.EventEmitter<MissionItem | undefined | null | void> = new vscode.EventEmitter<MissionItem | undefined | null | void>();
    readonly onDidChangeTreeData: vscode.Event<MissionItem | undefined | null | void> = this._onDidChangeTreeData.event;
    private _client: TFNClient;

    constructor(client: TFNClient) {
        this._client = client;
    }

    refresh(): void {
        this._onDidChangeTreeData.fire();
    }

    getTreeItem(element: MissionItem): vscode.TreeItem {
        return element;
    }

    async getChildren(element?: MissionItem): Promise<MissionItem[]> {
        if (element) {
            // Children of a mission - squads
            return this.getSquadsForMission(element.mission);
        }

        // Root level - missions
        try {
            const missions = await this._client.listMissions();
            return missions.map(m => new MissionItem(m));
        } catch {
            return [new MissionItem({ slug: 'error', objective: 'Failed to load missions', status: 'error', createdAt: '' }, vscode.TreeItemCollapsibleState.None)];
        }
    }

    private async getSquadsForMission(mission: Mission): Promise<MissionItem[]> {
        // This would need a method to get squads for a mission
        // For now return placeholder
        return [
            new MissionItem({ slug: 'squads', objective: 'Squad data requires TFN API', status: 'info', createdAt: '' }, vscode.TreeItemCollapsibleState.None)
        ];
    }
}

export class MissionItem extends vscode.TreeItem {
    constructor(
        public readonly mission: Mission,
        public readonly collapsibleState: vscode.TreeItemCollapsibleState = vscode.TreeItemCollapsibleState.Collapsed
    ) {
        super(mission.slug, collapsibleState);
        this.tooltip = `${mission.objective}\nStatus: ${mission.status}`;
        this.description = mission.status;
        this.contextValue = 'mission';

        // Set icon based on status
        switch (mission.status) {
            case 'active':
                this.iconPath = new vscode.ThemeIcon('play-circle', new vscode.ThemeColor('charts.green'));
                break;
            case 'completed':
                this.iconPath = new vscode.ThemeIcon('check-circle', new vscode.ThemeColor('charts.blue'));
                break;
            case 'failed':
                this.iconPath = new vscode.ThemeIcon('error', new vscode.ThemeColor('charts.red'));
                break;
            case 'pending':
                this.iconPath = new vscode.ThemeIcon('clock', new vscode.ThemeColor('charts.yellow'));
                break;
            default:
                this.iconPath = new vscode.ThemeIcon('question');
        }

        this.command = {
            command: 'tfn.viewMission',
            title: 'View Mission',
            arguments: [mission]
        };
    }
}