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
exports.MissionEditor = void 0;
// Mission Editor - Provides IntelliSense for tfn.yaml mission files
const vscode = __importStar(require("vscode"));
class MissionEditor {
    constructor(context, client) {
        this._disposables = [];
        this._context = context;
        this._client = client;
        this._registerProviders();
    }
    _registerProviders() {
        const selector = { scheme: 'file', pattern: '**/tfn.yaml' };
        // Register completion provider
        const completionProvider = vscode.languages.registerCompletionItemProvider(selector, {
            provideCompletionItems: this._provideCompletions.bind(this)
        }, ':', '-', ' ', '\t');
        this._disposables.push(completionProvider);
        // Register hover provider
        const hoverProvider = vscode.languages.registerHoverProvider(selector, {
            provideHover: this._provideHover.bind(this)
        });
        this._disposables.push(hoverProvider);
        // Register document validation
        const diagnosticCollection = vscode.languages.createDiagnosticCollection('tfn');
        this._disposables.push(diagnosticCollection);
        const docChangeListener = vscode.workspace.onDidChangeTextDocument(e => {
            if (e.document.fileName.endsWith('tfn.yaml') || e.document.fileName.endsWith('tfn.yml')) {
                this._validateDocument(e.document, diagnosticCollection);
            }
        });
        this._disposables.push(docChangeListener);
        vscode.workspace.onDidOpenTextDocument(doc => {
            if (doc.fileName.endsWith('tfn.yaml') || doc.fileName.endsWith('tfn.yml')) {
                this._validateDocument(doc, diagnosticCollection);
            }
        }, null, this._disposables);
        // Register code actions provider
        const codeActionProvider = vscode.languages.registerCodeActionsProvider(selector, {
            provideCodeActions: this._provideCodeActions.bind(this)
        });
        this._disposables.push(codeActionProvider);
    }
    _provideCompletions(document, position, token, context) {
        const line = document.lineAt(position).text.substring(0, position.character);
        const items = [];
        // Top-level keys
        if (line.trim() === '' || line.trim().endsWith(':')) {
            const topLevelKeys = [
                { key: 'mission', desc: 'Mission configuration' },
                { key: 'squads', desc: 'Squad definitions' },
                { key: 'gates', desc: 'Quality gates' },
                { key: 'routines', desc: 'Standing routines' },
                { key: 'armory', desc: 'Armory references' },
                { key: 'variables', desc: 'Global variables' }
            ];
            for (const k of topLevelKeys) {
                const item = new vscode.CompletionItem(k.key, vscode.CompletionItemKind.Property);
                item.detail = k.desc;
                item.insertText = `${k.key}:\n  `;
                items.push(item);
            }
        }
        // Mission sub-keys
        if (line.includes('mission:')) {
            const missionKeys = [
                { key: 'name', desc: 'Mission name', type: 'string' },
                { key: 'objective', desc: 'Mission objective', type: 'string' },
                { key: 'slug', desc: 'Mission slug (auto-generated if omitted)', type: 'string' },
                { key: 'priority', desc: 'Priority level', type: 'enum', values: ['critical', 'high', 'normal', 'low'] },
                { key: 'tags', desc: 'Mission tags', type: 'array' }
            ];
            for (const k of missionKeys) {
                const item = new vscode.CompletionItem(k.key, vscode.CompletionItemKind.Property);
                item.detail = k.desc;
                if (k.type === 'enum' && k.values) {
                    item.insertText = `${k.key}: ${k.values[0]}`;
                }
                else if (k.type === 'array') {
                    item.insertText = `${k.key}:\n  - `;
                }
                else {
                    item.insertText = `${k.key}: `;
                }
                items.push(item);
            }
        }
        // Squads sub-keys
        if (line.includes('squads:')) {
            const squadKeys = [
                { key: 'name', desc: 'Squad name', type: 'string' },
                { key: 'size', desc: 'Number of agents', type: 'number' },
                { key: 'template', desc: 'Squad template', type: 'enum', values: ['toc', 'dev', 'research', 'security', 'custom'] },
                { key: 'agents', desc: 'Agent definitions', type: 'array' },
                { key: 'routines', desc: 'Squad routines', type: 'array' }
            ];
            for (const k of squadKeys) {
                const item = new vscode.CompletionItem(k.key, vscode.CompletionItemKind.Property);
                item.detail = k.desc;
                if (k.type === 'enum' && k.values) {
                    item.insertText = `${k.key}: ${k.values[0]}`;
                }
                else if (k.type === 'array') {
                    item.insertText = `${k.key}:\n  - `;
                }
                else {
                    item.insertText = `${k.key}: `;
                }
                items.push(item);
            }
        }
        // Gates sub-keys
        if (line.includes('gates:')) {
            const gateKeys = [
                { key: 'preDeploy', desc: 'Pre-deployment checks', type: 'array' },
                { key: 'postDeploy', desc: 'Post-deployment checks', type: 'array' },
                { key: 'quality', desc: 'Quality gates', type: 'array' },
                { key: 'security', desc: 'Security gates', type: 'array' }
            ];
            for (const k of gateKeys) {
                const item = new vscode.CompletionItem(k.key, vscode.CompletionItemKind.Property);
                item.detail = k.desc;
                item.insertText = `${k.key}:\n  - `;
                items.push(item);
            }
        }
        return items;
    }
    _provideHover(document, position, token) {
        const wordRange = document.getWordRangeAtPosition(position);
        if (!wordRange)
            return undefined;
        const word = document.getText(wordRange);
        const hovers = {
            'mission': 'Mission configuration block. Defines the mission name, objective, and metadata.',
            'objective': 'A clear, concise statement of what the mission aims to achieve.',
            'slug': 'Unique identifier for the mission. Auto-generated from name if omitted.',
            'priority': 'Mission priority: critical, high, normal, or low.',
            'squads': 'Array of squad definitions for this mission.',
            'name': 'Name of the squad or agent.',
            'size': 'Number of agents in the squad.',
            'template': 'Squad template: toc (Tactical Operations Center), dev (Development), research, security, or custom.',
            'agents': 'Array of agent definitions.',
            'role': 'Agent role: commander, planner, executor, reviewer, researcher, etc.',
            'model': 'AI model to use for this agent.',
            'gates': 'Quality gates that must pass for mission progression.',
            'routines': 'Standing routines that run periodically.',
            'armory': 'References to armory items (skills, repositories, agents).',
            'variables': 'Global variables accessible to all agents.'
        };
        const markdown = hovers[word];
        if (markdown) {
            return new vscode.Hover(new vscode.MarkdownString(markdown));
        }
        return undefined;
    }
    _validateDocument(document, collection) {
        const diagnostics = [];
        const text = document.getText();
        const lines = text.split('\n');
        // Check for required fields
        let hasMission = false;
        let hasObjective = false;
        let inMission = false;
        let indentLevel = 0;
        for (let i = 0; i < lines.length; i++) {
            const line = lines[i];
            const trimmed = line.trim();
            if (trimmed.startsWith('mission:')) {
                inMission = true;
                hasMission = true;
                indentLevel = line.length - trimmed.length;
                continue;
            }
            if (inMission && trimmed.startsWith('objective:')) {
                hasObjective = true;
            }
            // Check if we've left the mission block
            if (inMission && trimmed && line.length - trimmed.length <= indentLevel && !trimmed.startsWith('#')) {
                inMission = false;
            }
        }
        if (!hasMission) {
            diagnostics.push(new vscode.Diagnostic(new vscode.Range(0, 0, 0, 0), 'Missing required "mission" block', vscode.DiagnosticSeverity.Error));
        }
        else if (!hasObjective) {
            diagnostics.push(new vscode.Diagnostic(new vscode.Range(0, 0, 0, 0), 'Mission block missing required "objective" field', vscode.DiagnosticSeverity.Error));
        }
        // Validate YAML syntax
        try {
            // Simple YAML validation - check for common issues
            for (let i = 0; i < lines.length; i++) {
                const line = lines[i];
                if (line.includes(':') && !line.trim().startsWith('#')) {
                    const colonIndex = line.indexOf(':');
                    const key = line.substring(0, colonIndex).trim();
                    const value = line.substring(colonIndex + 1).trim();
                    // Check for tabs (YAML doesn't allow tabs)
                    if (line.includes('\t')) {
                        diagnostics.push(new vscode.Diagnostic(new vscode.Range(i, 0, i, line.length), 'YAML does not allow tabs. Use spaces for indentation.', vscode.DiagnosticSeverity.Error));
                    }
                }
            }
        }
        catch { }
        collection.set(document.uri, diagnostics);
    }
    _provideCodeActions(document, range, context, token) {
        const actions = [];
        // Add mission template
        if (document.getText().trim() === '') {
            const action = new vscode.CodeAction('Insert TFN Mission Template', vscode.CodeActionKind.QuickFix);
            action.edit = new vscode.WorkspaceEdit();
            const template = `mission:
  name: "New Mission"
  objective: "Describe the mission objective here"
  priority: normal
  tags: []

squads:
  - name: "Alpha Squad"
    size: 4
    template: dev
    agents:
      - role: "commander"
        model: "claude-3-5-sonnet"
      - role: "planner"
        model: "gpt-4o"
      - role: "executor"
        model: "claude-3-5-sonnet"
      - role: "reviewer"
        model: "gpt-4o"

gates:
  preDeploy:
    - "tfn doctor"
    - "tfn mission validate"
  quality:
    - "lint"
    - "test"
    - "security-scan"

routines:
  - name: "TOC Status Check"
    interval: "5m"
    command: "tfn toc"
  - name: "Autonomous Loop"
    interval: "30m"
    command: "tfn autonomous"
`;
            action.edit.insert(document.uri, new vscode.Position(0, 0), template);
            actions.push(action);
        }
        return actions;
    }
    dispose() {
        this._disposables.forEach(d => d.dispose());
    }
}
exports.MissionEditor = MissionEditor;
//# sourceMappingURL=missionEditor.js.map