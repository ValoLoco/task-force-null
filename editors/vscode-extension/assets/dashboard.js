// TFN Dashboard Webview Script
const vscode = acquireVsCodeApi();

let currentMissions = [];
let currentTocStatus = '';

document.addEventListener('DOMContentLoaded', () => {
    const refreshBtn = document.getElementById('refreshBtn');
    const deployBtn = document.getElementById('deployBtn');
    const deployModal = document.getElementById('deployModal');
    const cancelDeploy = document.getElementById('cancelDeploy');
    const confirmDeploy = document.getElementById('confirmDeploy');
    const deployMission = document.getElementById('deployMission');
    const deployArgs = document.getElementById('deployArgs');

    refreshBtn.addEventListener('click', () => {
        vscode.postMessage({ command: 'refresh' });
    });

    deployBtn.addEventListener('click', () => {
        deployModal.classList.remove('hidden');
        deployMission.focus();
    });

    cancelDeploy.addEventListener('click', () => {
        deployModal.classList.add('hidden');
        deployMission.value = '';
        deployArgs.value = '';
    });

    confirmDeploy.addEventListener('click', () => {
        const mission = deployMission.value.trim();
        if (!mission) {
            deployMission.focus();
            return;
        }
        vscode.postMessage({ command: 'deploy', mission });
        deployModal.classList.add('hidden');
        deployMission.value = '';
        deployArgs.value = '';
    });

    deployMission.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            confirmDeploy.click();
        } else if (e.key === 'Escape') {
            cancelDeploy.click();
        }
    });

    // Close modal on backdrop click
    deployModal.addEventListener('click', (e) => {
        if (e.target === deployModal) {
            cancelDeploy.click();
        }
    });

    // Listen for messages from extension
    window.addEventListener('message', event => {
        const message = event.data;
        switch (message.command) {
            case 'update':
                currentMissions = message.missions || [];
                currentTocStatus = message.tocStatus || '';
                renderMissions(currentMissions);
                renderTocStatus(currentTocStatus);
                updateStatusIndicator(message.ready, message.cloudMode);
                break;
            case 'error':
                showError(message.message);
                break;
        }
    });
});

function updateStatusIndicator(ready, cloudMode) {
    const indicator = document.getElementById('statusIndicator');
    if (!ready) {
        indicator.textContent = '⚠ Not Configured';
        indicator.className = 'status-indicator error';
    } else if (cloudMode) {
        indicator.textContent = '☁ Cloud Mode';
        indicator.className = 'status-indicator cloud';
    } else {
        indicator.textContent = '✓ Ready';
        indicator.className = 'status-indicator ready';
    }
}

function renderMissions(missions) {
    const container = document.getElementById('missionsList');
    if (!missions.length) {
        container.innerHTML = '<div class="empty-state">No missions found</div>';
        return;
    }

    container.innerHTML = missions.map(mission => `
        <div class="list-item" data-slug="${mission.slug}">
            <div class="list-item-header">
                <span class="list-item-title">${escapeHtml(mission.slug)}</span>
                <span class="list-item-status status-${mission.status}">${mission.status}</span>
            </div>
            <div class="list-item-detail">${escapeHtml(mission.objective || '')}</div>
        </div>
    `).join('');

    // Add click handlers
    container.querySelectorAll('.list-item').forEach(item => {
        item.addEventListener('click', () => {
            const slug = item.dataset.slug;
            vscode.postMessage({ command: 'viewMission', slug });
        });
    });
}

function renderTocStatus(status) {
    const container = document.getElementById('tocStatus');
    container.textContent = status || 'No TOC status available';
}

function showError(message) {
    const container = document.getElementById('tocStatus');
    container.innerHTML = `<div style="color: var(--vscode-charts-red);">Error: ${escapeHtml(message)}</div>`;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}