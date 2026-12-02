import * as vscode from 'vscode';
import { TFNClient } from './tfnClient';
export declare class MissionEditor implements vscode.Disposable {
    private _context;
    private _client;
    private _disposables;
    constructor(context: vscode.ExtensionContext, client: TFNClient);
    private _registerProviders;
    private _provideCompletions;
    private _provideHover;
    private _validateDocument;
    private _provideCodeActions;
    dispose(): void;
}
//# sourceMappingURL=missionEditor.d.ts.map