// Armory Tree Data Provider
import * as vscode from 'vscode';
import { TFNClient, ArmoryItem } from './tfnClient';

// Base class for all armory tree items
export abstract class ArmoryTreeItemBase extends vscode.TreeItem {
    abstract readonly itemType: 'category' | 'item';
}

// Category item (group header)
export class ArmoryCategoryItem extends ArmoryTreeItemBase {
    readonly itemType = 'category' as const;
    
    constructor(
        public readonly category: string,
        public readonly items: ArmoryItem[]
    ) {
        super(category, vscode.TreeItemCollapsibleState.Expanded);
        this.description = `${items.length} items`;
        this.contextValue = 'armoryCategory';
        this.iconPath = new vscode.ThemeIcon(this.getIconForCategory(category));
    }

    private getIconForCategory(category: string): string {
        switch (category) {
            case 'skill': return 'tools';
            case 'repository': return 'repo';
            case 'agent': return 'robot';
            case 'template': return 'file-code';
            default: return 'package';
        }
    }
}

// Individual armory item
export class ArmoryItemTreeItem extends ArmoryTreeItemBase {
    readonly itemType = 'item' as const;
    
    constructor(
        public readonly item: ArmoryItem,
        public readonly collapsibleState: vscode.TreeItemCollapsibleState = vscode.TreeItemCollapsibleState.None
    ) {
        super(item.name, collapsibleState);
        this.tooltip = `${item.description}\nType: ${item.type}\nTags: ${item.tags.join(', ')}`;
        this.description = item.type;
        this.contextValue = 'armoryItem';

        switch (item.type) {
            case 'skill': this.iconPath = new vscode.ThemeIcon('tools'); break;
            case 'repository': this.iconPath = new vscode.ThemeIcon('repo'); break;
            case 'agent': this.iconPath = new vscode.ThemeIcon('robot'); break;
            case 'template': this.iconPath = new vscode.ThemeIcon('file-code'); break;
            default: this.iconPath = new vscode.ThemeIcon('package');
        }

        this.command = {
            command: 'tfn.armoryItemSelected',
            title: 'View Armory Item',
            arguments: [item]
        };
    }
}

// Error item
export class ArmoryErrorItem extends ArmoryTreeItemBase {
    readonly itemType = 'item' as const;
    
    constructor(message: string) {
        super(message, vscode.TreeItemCollapsibleState.None);
        this.description = 'error';
        this.contextValue = 'armoryError';
        this.iconPath = new vscode.ThemeIcon('error');
    }
}

export class ArmoryTreeProvider implements vscode.TreeDataProvider<ArmoryTreeItemBase> {
    private _onDidChangeTreeData: vscode.EventEmitter<ArmoryTreeItemBase | undefined | null | void> = new vscode.EventEmitter<ArmoryTreeItemBase | undefined | null | void>();
    readonly onDidChangeTreeData: vscode.Event<ArmoryTreeItemBase | undefined | null | void> = this._onDidChangeTreeData.event;
    private _client: TFNClient;
    private _cachedItems: ArmoryItem[] = [];

    constructor(client: TFNClient) {
        this._client = client;
    }

    refresh(): void {
        this._cachedItems = [];
        this._onDidChangeTreeData.fire();
    }

    getTreeItem(element: ArmoryTreeItemBase): vscode.TreeItem {
        return element;
    }

    async getChildren(element?: ArmoryTreeItemBase): Promise<ArmoryTreeItemBase[]> {
        if (element) {
            // Category expanded - show items
            if (element instanceof ArmoryCategoryItem) {
                return element.items.map(item => new ArmoryItemTreeItem(item));
            }
            return [];
        }

        // Root level - categories
        if (this._cachedItems.length === 0) {
            try {
                this._cachedItems = await this._client.armorySearch('', []);
            } catch {
                return [new ArmoryErrorItem('Failed to load armory')];
            }
        }

        // Group by type
        const groups = new Map<string, ArmoryItem[]>();
        for (const item of this._cachedItems) {
            const type = item.type;
            if (!groups.has(type)) {
                groups.set(type, []);
            }
            groups.get(type)!.push(item);
        }

        return Array.from(groups.entries()).map(([type, items]) => 
            new ArmoryCategoryItem(type, items)
        );
    }

    async search(query: string, tags: string[] = []): Promise<void> {
        try {
            this._cachedItems = await this._client.armorySearch(query, tags);
            this.refresh();
        } catch (error: any) {
            vscode.window.showErrorMessage(`Armory search failed: ${error.message}`);
        }
    }
}