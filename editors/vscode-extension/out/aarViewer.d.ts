import * as vscode from 'vscode';
import { TFNClient } from './tfnClient';
export declare class AARViewer implements vscode.Disposable {
    private _context;
    private _client;
    private _panel?;
    private _disposables;
    constructor(context: vscode.ExtensionContext, client: TFNClient);
    show(): Promise<void>;
    private _listAARs;
    private _findAARFiles;
    private _loadAAR;
    private _getHtmlForWebview;
    dispose(): void;
}
//# sourceMappingURL=aarViewer.d.ts.map