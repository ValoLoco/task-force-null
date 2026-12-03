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
exports.MissionItem = exports.MissionsTreeProvider = void 0;
// Missions Tree Data Provider
const vscode = __importStar(require("vscode"));
class MissionsTreeProvider {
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
            // Children of a mission - squads
            return this.getSquadsForMission(element.mission);
        }
        // Root level - missions
        try {
            const missions = await this._client.listMissions();
            return missions.map(m => new MissionItem(m));
        }
        catch {
            return [new MissionItem({ slug: 'error', objective: 'Failed to load missions', status: 'error', createdAt: '' }, vscode.TreeItemCollapsibleState.None)];
        }
    }
    async getSquadsForMission(mission) {
        // This would need a method to get squads for a mission
        // For now return placeholder
        return [
            new MissionItem({ slug: 'squads', objective: 'Squad data requires TFN API', status: 'info', createdAt: '' }, vscode.TreeItemCollapsibleState.None)
        ];
    }
}
exports.MissionsTreeProvider = MissionsTreeProvider;
class MissionItem extends vscode.TreeItem {
    constructor(mission, collapsibleState = vscode.TreeItemCollapsibleState.Collapsed) {
        super(mission.slug, collapsibleState);
        this.mission = mission;
        this.collapsibleState = collapsibleState;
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
exports.MissionItem = MissionItem;
//# sourceMappingURL=missionsTree.js.map