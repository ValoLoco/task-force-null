import * as vscode from 'vscode';
import { TFNClient, Mission } from './tfnClient';
export declare class MissionsTreeProvider implements vscode.TreeDataProvider<MissionItem> {
    private _onDidChangeTreeData;
    readonly onDidChangeTreeData: vscode.Event<MissionItem | undefined | null | void>;
    private _client;
    constructor(client: TFNClient);
    refresh(): void;
    getTreeItem(element: MissionItem): vscode.TreeItem;
    getChildren(element?: MissionItem): Promise<MissionItem[]>;
    private getSquadsForMission;
}
export declare class MissionItem extends vscode.TreeItem {
    readonly mission: Mission;
    readonly collapsibleState: vscode.TreeItemCollapsibleState;
    constructor(mission: Mission, collapsibleState?: vscode.TreeItemCollapsibleState);
}
//# sourceMappingURL=missionsTree.d.ts.map