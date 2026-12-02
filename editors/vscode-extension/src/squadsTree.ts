// Squads Tree Data Provider
import * as vscode from 'vscode';
import { TFNClient, Squad, Agent } from './tfnClient';

// Base class for squad tree items
export abstract class SquadTreeItemBase extends vscode.TreeItem {
    abstract readonly itemType: 'squad' | 'agent';
}

// Squad item
export class SquadItem extends SquadTreeItemBase {
    readonly itemType = 'squad' as const;
    
    constructor(
        public readonly squad: Squad,
        public readonly collapsibleState: vscode.TreeItemCollapsibleState = vscode.TreeItemCollapsibleState.Collapsed
    ) {
        super(squad.name, collapsibleState);
        this.tooltip = `Squad: ${squad.name}\nMission: ${squad.mission}\nStatus: ${squad.status}\nAgents: ${squad.agents.length}`;
        this.description = `${squad.status} • ${squad.agents.length} agents`;
        this.contextValue = 'squad';

        switch (squad.status) {
            case 'running':
                this.iconPath = new vscode.ThemeIcon('play-circle', new vscode.ThemeColor('charts.green'));
                break;
            case 'completed':
                this.iconPath = new vscode.ThemeIcon('check-circle', new vscode.ThemeColor('charts.blue'));
                break;
            case 'failed':
                this.iconPath = new vscode.ThemeIcon('error', new vscode.ThemeColor('charts.red'));
                break;
            default:
                this.iconPath = new vscode.ThemeIcon('circle-outline');
        }
    }
}

// Agent item
export class AgentItem extends SquadTreeItemBase {
    readonly itemType = 'agent' as const;
    
    constructor(public readonly agent: Agent) {
        super(agent.name, vscode.TreeItemCollapsibleState.None);
        this.tooltip = `${agent.name} (${agent.role})\nStatus: ${agent.status}`;
        this.description = `${agent.role} • ${agent.status}`;
        this.contextValue = 'agent';
        this.iconPath = new vscode.ThemeIcon('person');
    }
}

// Placeholder/Info item
export class SquadInfoItem extends SquadTreeItemBase {
    readonly itemType = 'squad' as const;
    
    constructor(message: string) {
        super(message, vscode.TreeItemCollapsibleState.None);
        this.description = 'info';
        this.contextValue = 'squadInfo';
        this.iconPath = new vscode.ThemeIcon('info');
    }
}

export class SquadsTreeProvider implements vscode.TreeDataProvider<SquadTreeItemBase> {
    private _onDidChangeTreeData: vscode.EventEmitter<SquadTreeItemBase | undefined | null | void> = new vscode.EventEmitter<SquadTreeItemBase | undefined | null | void>();
    readonly onDidChangeTreeData: vscode.Event<SquadTreeItemBase | undefined | null | void> = this._onDidChangeTreeData.event;
    private _client: TFNClient;

    constructor(client: TFNClient) {
        this._client = client;
    }

    refresh(): void {
        this._onDidChangeTreeData.fire();
    }

    getTreeItem(element: SquadTreeItemBase): vscode.TreeItem {
        return element;
    }

    async getChildren(element?: SquadTreeItemBase): Promise<SquadTreeItemBase[]> {
        if (element) {
            // Children of a squad - agents
            if (element instanceof SquadItem) {
                return element.squad.agents.map(a => new AgentItem(a));
            }
            return [];
        }

        // Root level - squads (would need API to list all squads)
        // For now, return placeholder
        return [
            new SquadInfoItem('Squad data requires TFN API')
        ];
    }
}