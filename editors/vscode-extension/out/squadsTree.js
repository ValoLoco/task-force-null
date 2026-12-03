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
exports.SquadsTreeProvider = exports.SquadInfoItem = exports.AgentItem = exports.SquadItem = exports.SquadTreeItemBase = void 0;
// Squads Tree Data Provider
const vscode = __importStar(require("vscode"));
// Base class for squad tree items
class SquadTreeItemBase extends vscode.TreeItem {
}
exports.SquadTreeItemBase = SquadTreeItemBase;
// Squad item
class SquadItem extends SquadTreeItemBase {
    constructor(squad, collapsibleState = vscode.TreeItemCollapsibleState.Collapsed) {
        super(squad.name, collapsibleState);
        this.squad = squad;
        this.collapsibleState = collapsibleState;
        this.itemType = 'squad';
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
exports.SquadItem = SquadItem;
// Agent item
class AgentItem extends SquadTreeItemBase {
    constructor(agent) {
        super(agent.name, vscode.TreeItemCollapsibleState.None);
        this.agent = agent;
        this.itemType = 'agent';
        this.tooltip = `${agent.name} (${agent.role})\nStatus: ${agent.status}`;
        this.description = `${agent.role} • ${agent.status}`;
        this.contextValue = 'agent';
        this.iconPath = new vscode.ThemeIcon('person');
    }
}
exports.AgentItem = AgentItem;
// Placeholder/Info item
class SquadInfoItem extends SquadTreeItemBase {
    constructor(message) {
        super(message, vscode.TreeItemCollapsibleState.None);
        this.itemType = 'squad';
        this.description = 'info';
        this.contextValue = 'squadInfo';
        this.iconPath = new vscode.ThemeIcon('info');
    }
}
exports.SquadInfoItem = SquadInfoItem;
class SquadsTreeProvider {
    constructor(client) {
        this._onDidChangeTreeData = new vscode.EventEmitter();
        this.onDidChangeTreeData = this._onDidChangeTreeData.event;
        this._client = client;
    }
    refresh() {
        this._onDidChangeTreeData.fire();
    }
    getTreeItem(element) {
        return element;
    }
    async getChildren(element) {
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
exports.SquadsTreeProvider = SquadsTreeProvider;
//# sourceMappingURL=squadsTree.js.map