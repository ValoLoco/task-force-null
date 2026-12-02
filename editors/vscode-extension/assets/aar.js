// TFN AAR Viewer Webview Script
const vscode = acquireVsCodeApi();

let currentMissions = [];
let selectedMission = null;

document.addEventListener('DOMContentLoaded', () => {
    const refreshBtn = document.getElementById('refreshBtn');
    refreshBtn.addEventListener('click', () => {
        vscode.postMessage({ command: 'listAARs' });
    });

    window.addEventListener('message', event => {
        const message = event.data;
        switch (message.command) {
            case 'aarList':
                currentMissions = message.missions || [];
                renderMissionList(currentMissions);
                break;
            case 'aarContent':
                renderAARContent(message.missionSlug, message.content, message.exists);
                break;
            case 'error':
                showError(message.message);
                break;
        }
    });

    // Initial load
    vscode.postMessage({ command: 'listAARs' });
});

function renderMissionList(missions) {
    const container = document.getElementById('aarList');
    if (!missions.length) {
        container.innerHTML = '<div class="empty-state">No missions found</div>';
        return;
    }

    container.innerHTML = missions.map(mission => `
        <div class="aar-list-item ${selectedMission === mission.slug ? 'selected' : ''}" data-slug="${mission.slug}">
            <div class="aar-list-item-title">${escapeHtml(mission.slug)}</div>
            <div class="aar-list-item-meta">
                <span class="aar-badge badge-${mission.status}">${mission.status}</span>
                <span class="aar-badge badge-${mission.hasAAR ? 'has-aar' : 'no-aar'}">${mission.hasAAR ? 'AAR ✓' : 'No AAR'}</span>
            </div>
        </div>
    `).join('');

    container.querySelectorAll('.aar-list-item').forEach(item => {
        item.addEventListener('click', () => {
            const slug = item.dataset.slug;
            selectedMission = slug;
            container.querySelectorAll('.aar-list-item').forEach(i => i.classList.remove('selected'));
            item.classList.add('selected');
            vscode.postMessage({ command: 'loadAAR', missionSlug: slug });
        });
    });
}

function renderAARContent(missionSlug, content, exists) {
    const container = document.getElementById('aarContent');
    
    if (!exists) {
        container.innerHTML = `<div class="empty-state">${content}</div>`;
        return;
    }

    // Simple markdown rendering
    container.innerContent = renderMarkdown(content);
}

function renderMarkdown(text) {
    // Escape HTML first
    let html = escapeHtml(text);
    
    // Headers
    html = html.replace(/^### (.*$)/gm, '<h3>$1</h3>');
    html = html.replace(/^## (.*$)/gm, '<h2>$1</h2>');
    html = html.replace(/^# (.*$)/gm, '<h1>$1</h1>');
    
    // Bold and italic
    html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    html = html.replace(/\*(.+?)\*/g, '<em>$1</em>');
    
    // Code blocks
    html = html.replace(/```([\s\S]*?)```/g, '<pre><code>$1</code></pre>');
    html = html.replace(/`([^`]+)`/g, '<code>$1</code>');
    
    // Links
    html = html.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank">$1</a>');
    
    // Blockquotes
    html = html.replace(/^> (.*$)/gm, '<blockquote>$1</blockquote>');
    
    // Horizontal rule
    html = html.replace(/^---$/gm, '<hr>');
    
    // Lists
    html = html.replace(/^- (.*$)/gm, '<li>$1</li>');
    html = html.replace(/(<li>.*<\/li>)/s, '<ul>$1</ul>');
    
    // Paragraphs
    html = html.replace(/^(.+)$/gm, '<p>$1</p>');
    html = html.replace(/<p><h([1-6])>/g, '<h$1>');
    html = html.replace(/<\/h([1-6])><\/p>/g, '</h$1>');
    html = html.replace(/<p><pre>/g, '<pre>');
    html = html.replace(/<\/pre><\/p>/g, '</pre>');
    html = html.replace(/<p><ul>/g, '<ul>');
    html = html.replace(/<\/ul><\/p>/g, '</ul>');
    html = html.replace(/<p><blockquote>/g, '<blockquote>');
    html = html.replace(/<\/blockquote><\/p>/g, '</blockquote>');
    html = html.replace(/<p><hr><\/p>/g, '<hr>');
    
    // Clean up empty paragraphs
    html = html.replace(/<p><\/p>/g, '');
    
    return html;
}

function showError(message) {
    const container = document.getElementById('aarContent');
    container.innerHTML = `<div class="empty-state" style="color: var(--vscode-charts-red);">Error: ${escapeHtml(message)}</div>`;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}