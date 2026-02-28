import * as vscode from 'vscode';
import { spawn } from 'child_process';
import * as path from 'path';

export function activate(context: vscode.ExtensionContext) {

    const command = vscode.commands.registerCommand(
        'boilerplate-generator-agent.generateBoilerplate',
        async () => {

            // 1️⃣ Ask user what to generate
            const prompt = await vscode.window.showInputBox({
                prompt: 'What project do you want to generate?',
                placeHolder: 'Example: Create node backend named my-api'
            });

            if (!prompt) {
                return;
            }

            // 2️⃣ Get workspace path
            const workspaceFolder = vscode.workspace.workspaceFolders?.[0];

            if (!workspaceFolder) {
                vscode.window.showErrorMessage('❌ Please open a project folder first.');
                return;
            }

            const workspacePath = workspaceFolder.uri.fsPath;

            vscode.window.showInformationMessage("🤖 AI Agent is generating your project...");

            runPythonAgent(prompt, workspacePath);
        }
    );

    context.subscriptions.push(command);
}

function runPythonAgent(prompt: string, workspacePath: string) {

    const agentPath = path.join(
        __dirname,
        '..',
        '..',        // go out of /out
        '..',        // go out of vscode-extension
        'agent',
        'agent.py'   // ← Single file
    );

    console.log('🔍 Agent Path:', agentPath);
    console.log('📁 Workspace:', workspacePath);
    console.log('💬 Prompt:', prompt);

    const pythonProcess = spawn('python', [
        agentPath,
        '--prompt', prompt,
        '--workspace', workspacePath
    ]);

    pythonProcess.stdout.on('data', (data: Buffer) => {
        const output = data.toString().trim();
        console.log(`Agent: ${output}`);
        
        // Show real-time progress in VS Code
        if (output.includes('🧠') || output.includes('🔧') || output.includes('✅')) {
            vscode.window.showInformationMessage(output);
        }
    });

    pythonProcess.stderr.on('data', (data: Buffer) => {
        const error = data.toString().trim();
        console.error(`❌ Agent Error: ${error}`);
        vscode.window.showErrorMessage(`Agent Error: ${error}`);
    });

    pythonProcess.on('close', (code) => {
        if (code === 0) {
            vscode.window.showInformationMessage('✅ Project generated successfully!');
            // Refresh file explorer to show new files
            vscode.commands.executeCommand('workbench.files.action.refreshFilesExplorer');
        } else {
            vscode.window.showErrorMessage(`❌ Agent exited with code ${code}`);
        }
    });

    pythonProcess.on('error', (err) => {
        vscode.window.showErrorMessage(`❌ Failed to start Python: ${err.message}`);
        console.error('Spawn error:', err);
    });
}

export function deactivate() {}