import * as vscode from 'vscode';
import { TFNClient, Squad, Agent } from './tfnClient';
export declare abstract class SquadTreeItemBase extends vscode.TreeItem {
    abstract readonly itemType: 'squad' | 'agent';
}
export declare class SquadItem extends SquadTreeItemBase {
    readonly squad: Squad;
    readonly collapsibleState: vscode.TreeItemCollapsibleState;
    readonly itemType: "squad";
    constructor(squad: Squad, collapsibleState?: vscode.TreeItemCollapsibleState);
}
export declare class AgentItem extends SquadTreeItemBase {
    readonly agent: Agent;
    readonly itemType: "agent";
    constructor(agent: Agent);
}
export declare class SquadInfoItem extends SquadTreeItemBase {
    readonly itemType: "squad";
    constructor(message: string);
}
export declare class SquadsTreeProvider implements vscode.TreeDataProvider<SquadTreeItemBase> {
    private _onDidChangeTreeData;
    readonly onDidChangeTreeData: vscode.Event<SquadTreeItemBase | undefined | null | void>;
    private _client;
    constructor(client: TFNClient);
    refresh(): void;
    getTreeItem(element: SquadTreeItemBase): vscode.TreeItem;
    getChildren(element?: SquadTreeItemBase): Promise<SquadTreeItemBase[]>;
}
//# sourceMappingURL=squadsTree.d.ts.map