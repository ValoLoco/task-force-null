import * as vscode from 'vscode';
import { TFNClient, ArmoryItem } from './tfnClient';
export declare abstract class ArmoryTreeItemBase extends vscode.TreeItem {
    abstract readonly itemType: 'category' | 'item';
}
export declare class ArmoryCategoryItem extends ArmoryTreeItemBase {
    readonly category: string;
    readonly items: ArmoryItem[];
    readonly itemType: "category";
    constructor(category: string, items: ArmoryItem[]);
    private getIconForCategory;
}
export declare class ArmoryItemTreeItem extends ArmoryTreeItemBase {
    readonly item: ArmoryItem;
    readonly collapsibleState: vscode.TreeItemCollapsibleState;
    readonly itemType: "item";
    constructor(item: ArmoryItem, collapsibleState?: vscode.TreeItemCollapsibleState);
}
export declare class ArmoryErrorItem extends ArmoryTreeItemBase {
    readonly itemType: "item";
    constructor(message: string);
}
export declare class ArmoryTreeProvider implements vscode.TreeDataProvider<ArmoryTreeItemBase> {
    private _onDidChangeTreeData;
    readonly onDidChangeTreeData: vscode.Event<ArmoryTreeItemBase | undefined | null | void>;
    private _client;
    private _cachedItems;
    constructor(client: TFNClient);
    refresh(): void;
    getTreeItem(element: ArmoryTreeItemBase): vscode.TreeItem;
    getChildren(element?: ArmoryTreeItemBase): Promise<ArmoryTreeItemBase[]>;
    search(query: string, tags?: string[]): Promise<void>;
}
//# sourceMappingURL=armoryTree.d.ts.map