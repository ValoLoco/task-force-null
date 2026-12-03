import * as vscode from 'vscode';
import { TFNClient } from './tfnClient';
import { StatusBarManager } from './statusBar';
import { AARViewer } from './aarViewer';
import { MissionEditor } from './missionEditor';
export declare let tfnClient: TFNClient;
export declare let statusBarManager: StatusBarManager;
export declare let aaRViewer: AARViewer;
export declare let missionEditor: MissionEditor;
export declare function activate(context: vscode.ExtensionContext): Promise<void>;
export declare function deactivate(): void;
//# sourceMappingURL=extension.d.ts.map