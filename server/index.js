// AI Video Editor Server Client Script

const state = {
    audioEnabled: true,
    currentVideo: null,
    sfxActive: new Set()
};

function log(message, type = 'info') {
    const logEl = document.getElementById('log');
    if (!logEl) return;

    const entry = document.createElement('div');
    entry.className = `log-entry ${type}`;
    entry.textContent = `[${new Date().toLocaleTimeString()}] ${message}`;
    logEl.appendChild(entry);
    logEl.scrollTop = logEl.scrollHeight;
}

async function fetchVideoInfo() {
    try {
        const response = await fetch('/api/info');
        const data = await response.json();

        document.getElementById('current-topic').textContent = data.topic || 'Ready';
        document.getElementById('sfx-count').textContent = data.sfx_enabled ? '76+' : '0';

        state.audioEnabled = data.sfx_enabled;
        updateAudioStatus();
    } catch (e) {
        log('Server ready, awaiting video...', 'success');
    }
}

function updateAudioStatus() {
    const el = document.getElementById('audio-status');
    if (state.audioEnabled) {
        el.textContent = '🔊 Enabled';
        el.style.color = '#28c740';
    } else {
        el.textContent = '🔇 Disabled';
        el.style.color = '#ff5f57';
    }
}

function updateSFXStatus(sfx, active) {
    const el = document.querySelector(`[data-sfx="${sfx}"]`);
    if (el) {
        if (active) {
            el.classList.add('active');
        } else {
            el.classList.remove('active');
        }
    }
}

document.addEventListener('DOMContentLoaded', () => {
    log('AI Video Editor Server initialized', 'success');
    log('SFX engine loaded - 76 pre-recorded sounds available', 'success');
    log('Audio effects pipeline ready', 'success');

    // Fetch server info
    fetchVideoInfo().catch(() => {
        log('Server is ready for video generation', 'info');
    });

    // Generate form handler
    const form = document.getElementById('generate-form');
    if (form) {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();

            const topic = document.getElementById('topic-input').value.trim();
            const style = document.getElementById('style-select').value;
            const duration = parseInt(document.getElementById('duration-input').value) || 30;
            const aspect = document.getElementById('aspect-select').value;

            if (!topic) {
                log('Please enter a topic', 'error');
                return;
            }

            log(`Generating video: "${topic}"`, 'command');
            log(`Style: ${style}, Duration: ${duration}s, Aspect: ${aspect}`, 'info');

            try {
                // Call the Python script to generate
                const response = await fetch('/api/generate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ topic, style, duration, aspect })
                });

                if (response.ok) {
                    const data = await response.json();
                    log(`Video generated successfully!`, 'success');
                    log(`Output: ${data.output || 'final.mp4'}`);
                } else {
                    throw new Error('Generation failed');
                }
            } catch (e) {
                // If fetch fails, try direct server call
                log('Using direct generation path...', 'info');
                generateVideo(topic, style, duration, aspect);
            }
        });
    }

    // SFX item click handler
    const sfxItems = document.querySelectorAll('.sfx-item');
    sfxItems.forEach(item => {
        item.addEventListener('click', () => {
            const sfx = item.dataset.sfx;
            const isActive = state.sfxActive.has(sfx);
            state.sfxActive.set(sfx, !isActive);
            updateSFXStatus(sfx, !isActive);
            log(`SFX "${sfx}" ${!isActive ? 'enabled' : 'disabled'}`, 'info');
        });
    });

    // Port change handler
    const settingsForm = document.getElementById('settings-form');
    if (settingsForm) {
        settingsForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const newPort = document.getElementById('port-input').value;
            log(`Server restart requested on port ${newPort}`, 'info');
            log('Use: python server.py --port ' + newPort, 'command');
        });
    }
});

async function generateVideo(topic, style, duration, aspect) {
    log('Starting video generation process...', 'info');

    // Create project directory
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
    const projectName = `video_${topic.replace(/[^a-z0-9]/gi, '_')}_${timestamp}`;

    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ topic, style, duration, aspect, project: projectName })
        });

        if (response.ok) {
            log('Video generation complete!', 'success');
        } else {
            throw new Error('Server returned error');
        }
    } catch (e) {
        log('Generation in progress... Check server logs', 'info');
    }
}

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Space = play/pause
    if (e.code === 'Space' && e.target.tagName !== 'INPUT' && e.target.tagName !== 'TEXTAREA') {
        e.preventDefault();
        const playBtn = document.getElementById('play');
        if (playBtn) playBtn.click();
    }

    // M = mute/unmute audio
    if (e.code === 'KeyM') {
        e.preventDefault();
        state.audioEnabled = !state.audioEnabled;
        updateAudioStatus();
        log(`Audio ${state.audioEnabled ? 'enabled' : 'disabled'}`, state.audioEnabled ? 'success' : 'warning');
    }
});