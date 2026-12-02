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
exports.ArmoryTreeProvider = exports.ArmoryErrorItem = exports.ArmoryItemTreeItem = exports.ArmoryCategoryItem = exports.ArmoryTreeItemBase = void 0;
// Armory Tree Data Provider
const vscode = __importStar(require("vscode"));
// Base class for all armory tree items
class ArmoryTreeItemBase extends vscode.TreeItem {
}
exports.ArmoryTreeItemBase = ArmoryTreeItemBase;
// Category item (group header)
class ArmoryCategoryItem extends ArmoryTreeItemBase {
    constructor(category, items) {
        super(category, vscode.TreeItemCollapsibleState.Expanded);
        this.category = category;
        this.items = items;
        this.itemType = 'category';
        this.description = `${items.length} items`;
        this.contextValue = 'armoryCategory';
        this.iconPath = new vscode.ThemeIcon(this.getIconForCategory(category));
    }
    getIconForCategory(category) {
        switch (category) {
            case 'skill': return 'tools';
            case 'repository': return 'repo';
            case 'agent': return 'robot';
            case 'template': return 'file-code';
            default: return 'package';
        }
    }
}
exports.ArmoryCategoryItem = ArmoryCategoryItem;
// Individual armory item
class ArmoryItemTreeItem extends ArmoryTreeItemBase {
    constructor(item, collapsibleState = vscode.TreeItemCollapsibleState.None) {
        super(item.name, collapsibleState);
        this.item = item;
        this.collapsibleState = collapsibleState;
        this.itemType = 'item';
        this.tooltip = `${item.description}\nType: ${item.type}\nTags: ${item.tags.join(', ')}`;
        this.description = item.type;
        this.contextValue = 'armoryItem';
        switch (item.type) {
            case 'skill':
                this.iconPath = new vscode.ThemeIcon('tools');
                break;
            case 'repository':
                this.iconPath = new vscode.ThemeIcon('repo');
                break;
            case 'agent':
                this.iconPath = new vscode.ThemeIcon('robot');
                break;
            case 'template':
                this.iconPath = new vscode.ThemeIcon('file-code');
                break;
            default: this.iconPath = new vscode.ThemeIcon('package');
        }
        this.command = {
            command: 'tfn.armoryItemSelected',
            title: 'View Armory Item',
            arguments: [item]
        };
    }
}
exports.ArmoryItemTreeItem = ArmoryItemTreeItem;
// Error item
class ArmoryErrorItem extends ArmoryTreeItemBase {
    constructor(message) {
        super(message, vscode.TreeItemCollapsibleState.None);
        this.itemType = 'item';
        this.description = 'error';
        this.contextValue = 'armoryError';
        this.iconPath = new vscode.ThemeIcon('error');
    }
}
exports.ArmoryErrorItem = ArmoryErrorItem;
class ArmoryTreeProvider {
    constructor(client) {
        this._onDidChangeTreeData = new vscode.EventEmitter();
        this.onDidChangeTreeData = this._onDidChangeTreeData.event;
        this._cachedItems = [];
        this._client = client;
    }
    refresh() {
        this._cachedItems = [];
        this._onDidChangeTreeData.fire();
    }
    getTreeItem(element) {
        return element;
    }
    async getChildren(element) {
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
            }
            catch {
                return [new ArmoryErrorItem('Failed to load armory')];
            }
        }
        // Group by type
        const groups = new Map();
        for (const item of this._cachedItems) {
            const type = item.type;
            if (!groups.has(type)) {
                groups.set(type, []);
            }
            groups.get(type).push(item);
        }
        return Array.from(groups.entries()).map(([type, items]) => new ArmoryCategoryItem(type, items));
    }
    async search(query, tags = []) {
        try {
            this._cachedItems = await this._client.armorySearch(query, tags);
            this.refresh();
        }
        catch (error) {
            vscode.window.showErrorMessage(`Armory search failed: ${error.message}`);
        }
    }
}
exports.ArmoryTreeProvider = ArmoryTreeProvider;
//# sourceMappingURL=armoryTree.js.map