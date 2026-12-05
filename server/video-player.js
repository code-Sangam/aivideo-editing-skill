// AI Video Editor - Client-Side Video Player with Audio
// Handles video rendering with full SFX integration

class VideoPlayer {
    constructor() {
        this.D = 20; // Duration in seconds
        this.SPANS = []; // Active graphics spans
        this.canvas = null;
        this.ctx = null;
        this.T = 0; // Current time
        this.playing = false;
        this.last = 0;
        this.style = "creator-motion-graphics";
        this.sfxElements = {};
        this.audioContext = null;
        this.audioEnabled = true;

        this.init();
    }

    init() {
        // Get canvas
        const canvasEl = document.getElementById('stage');
        const videoEl = document.getElementById('video-player');

        if (canvasEl) {
            this.canvas = canvasEl;
            this.ctx = canvasEl.getContext('2d');
        }

        // Store video element reference
        this.videoEl = videoEl;

        // Set up audio context
        this.setupAudio();

        // Load style
        this.loadStyle();

        // Setup UI
        this.setupUI();
    }

    setupAudio() {
        try {
            // Check for AudioContext
            const AudioContext = window.AudioContext || window.webkitAudioContext;
            this.audioContext = new AudioContext();

            console.log("🔊 Audio Context initialized");
            this.updateAudioStatus();
        } catch (e) {
            console.warn("⚠️ Web Audio API not available");
            this.audioEnabled = false;
        }
    }

    async loadStyle() {
        try {
            // Load base.js and story.js
            const baseScript = await this.loadScript(`${this.style}/base.js`);
            const storyScript = await this.loadScript('story.js');

            // Story.js should define EDIT
            if (window.EDIT) {
                this.D = window.EDIT.D || 20;
                this.SPANS = window.EDIT.SPANS || [];
                console.log(`🎬 Loaded style: ${this.style}`);
                console.log(`⏱️  Duration: ${this.D}s`);
            }
        } catch (e) {
            console.error("Failed to load style:", e);
        }
    }

    loadScript(url) {
        return new Promise((resolve, reject) => {
            const script = document.createElement('script');
            script.src = url;
            script.onload = resolve;
            script.onerror = reject;
            document.head.appendChild(script);
        });
    }

    setupUI() {
        // Setup controls
        const playBtn = document.getElementById('play');
        const scrub = document.getElementById('scrub');
        const soundBtn = document.getElementById('sound');
        const fullscreenBtn = document.getElementById('fullscreen');

        if (playBtn) {
            playBtn.addEventListener('click', () => this.togglePlay());
        }

        if (scrub) {
            scrub.addEventListener('input', (e) => {
                this.T = parseFloat(e.target.value);
                this.updateTimeDisplay();
                this.frame(this.T);
            });
        }

        if (soundBtn) {
            soundBtn.addEventListener('click', () => {
                this.audioEnabled = !this.audioEnabled;
                this.updateAudioStatus();
            });
        }

        if (fullscreenBtn) {
            fullscreenBtn.addEventListener('click', () => {
                this.toggleFullscreen();
            });
        }

        // Spacebar for play/pause
        document.addEventListener('keydown', (e) => {
            if (e.code === 'Space') {
                e.preventDefault();
                this.togglePlay();
            }
            if (e.code === 'KeyM') {
                e.preventDefault();
                this.audioEnabled = !this.audioEnabled;
                this.updateAudioStatus();
            }
        });

        // Timeline marks
        this.updateMarks();
    }

    togglePlay() {
        this.playing = !this.playing;

        const playBtn = document.getElementById('play');
        if (playBtn) {
            playBtn.textContent = this.playing ? 'Pause' : 'Play';
        }

        if (this.playing) {
            this.last = performance.now();
            this.tick(this.last);
        }
    }

    updateAudioStatus() {
        const statusEl = document.getElementById('audio-status');
        if (statusEl) {
            statusEl.textContent = this.audioEnabled ? '🔊 Enabled' : '🔇 Disabled';
            statusEl.style.color = this.audioEnabled ? '#28c740' : '#ff5f57';
        }

        const soundBtn = document.getElementById('sound');
        if (soundBtn) {
            soundBtn.setAttribute('aria-pressed', this.audioEnabled);
        }
    }

    tick(now) {
        if (!this.playing) return;

        this.T += (now - this.last) / 1000;

        if (this.T >= this.D) {
            this.T = this.D;
            this.playing = false;
            this.updatePlayButton();
        }

        this.frame(this.T);
        this.last = now;

        requestAnimationFrame((n) => this.tick(n));
    }

    updatePlayButton() {
        const playBtn = document.getElementById('play');
        if (playBtn) {
            playBtn.textContent = this.playing ? 'Pause' : 'Play';
        }
    }

    updateTimeDisplay() {
        const timeEl = document.getElementById('time');
        if (timeEl) {
            const current = Math.floor(this.T / 60) + ':' + (this.T % 60).toFixed(1).padStart(4, '0');
            const total = this.D;
            const totalM = Math.floor(total / 60);
            const totalS = (total % 60).toFixed(1).padStart(4, '0');
            timeEl.textContent = current + ' / ' + totalM + ':' + totalS;
        }

        const scrub = document.getElementById('scrub');
        if (scrub) {
            scrub.value = this.T / this.D;
        }
    }

    updateMarks() {
        const marksEl = document.getElementById('marks');
        if (marksEl && this.SPANS.length > 0) {
            marksEl.innerHTML = this.SPANS.map(([a, b]) =>
                `<i style="left:${(a / this.D) * 100}%;width:${((b - a) / this.D) * 100}%"></i>`
            ).join('');
        }
    }

    inSpan(t) {
        return this.SPANS.some(([a, b]) => t >= a && t < b);
    }

    frame(t) {
        if (!this.ctx) return;

        this.ctx.setTransform(1, 0, 0, 1, 0, 0);
        this.ctx.globalAlpha = 1;
        this.ctx.globalCompositeOperation = 'source-over';
        this.ctx.filter = 'none';

        if (this.inSpan(t) && window.EDIT && window.EDIT.draw) {
            // Draw graphics
            window.EDIT.draw(this.ctx, t);
        } else {
            // Draw footage or background
            this.ctx.fillStyle = '#09090a';
            this.ctx.fillRect(0, 0, 1280, 720);
        }

        this.updateTimeDisplay();
    }

    playSfx(name, time, opts = {}) {
        if (!this.audioEnabled || !this.audioContext) return;

        try {
            const ac = this.audioContext;
            const gain = opts.gain || 0.7;
            const pan = opts.pan || 0;

            // Create oscillator for synthesized sound
            const oscillator = ac.createOscillator();
            const gainNode = ac.createGain();
            const panner = ac.createStereoPanner();

            oscillator.type = 'sine';
            oscillator.frequency.setValueAtTime(440, ac.currentTime);
            oscillator.frequency.exponentialRampToValueAtTime(220, ac.currentTime + (opts.dur || 0.2));

            gainNode.gain.setValueAtTime(0, ac.currentTime);
            gainNode.gain.gaussianRampToValueAtTime(gain, ac.currentTime + 0.01);
            gainNode.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + (opts.dur || 0.2));

            panner.pan.value = pan;

            oscillator.connect(gainNode);
            gainNode.connect(panner);
            panner.connect(ac.destination);

            oscillator.start(ac.currentTime);
            oscillator.stop(ac.currentTime + (opts.dur || 0.2) + 0.01);

            console.log(`🔊 Playing SFX: ${name} at ${time}s`);
        } catch (e) {
            console.warn("SFX playback error:", e);
        }
    }

    toggleFullscreen() {
        const stage = document.querySelector('.stage');
        if (stage) {
            if (document.fullscreenElement) {
                document.exitFullscreen();
            } else {
                stage.requestFullscreen();
            }
        }
    }
}

// Audio status update function
function updateAudioStatus() {
    const el = document.getElementById('audio-status');
    const player = window.videoPlayer;
    if (el && player) {
        el.textContent = player.audioEnabled ? '🔊 Enabled' : '🔇 Disabled';
        el.style.color = player.audioEnabled ? '#28c740' : '#ff5f57';
    }
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.videoPlayer = new VideoPlayer();
    console.log('🚀 Video Player initialized with audio support');
});