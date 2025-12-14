document.addEventListener('DOMContentLoaded', function() {
    const startBtn = document.getElementById('startBtn');
    const stopBtn = document.getElementById('stopBtn');
    const connectionStatus = document.getElementById('connectionStatus');
    const signalStatus = document.getElementById('signalStatus');
    const lastAnnouncement = document.getElementById('lastAnnouncement');
    const videoFeed = document.getElementById('videoFeed');

    let isRunning = false;
    let socket = null;

    // Initialize WebSocket connection
    function initializeWebSocket() {
        socket = new WebSocket('ws://localhost:8000/ws');

        socket.onopen = function() {
            connectionStatus.textContent = 'Camera Status: Connected';
            connectionStatus.style.color = '#2ecc71';
        };

        socket.onclose = function() {
            connectionStatus.textContent = 'Camera Status: Disconnected';
            connectionStatus.style.color = '#e74c3c';
            isRunning = false;
        };

        socket.onmessage = function(event) {
            const data = JSON.parse(event.data);
            
            // Update video feed
            if (data.image) {
                videoFeed.innerHTML = `<img src="data:image/jpeg;base64,${data.image}" alt="Video Feed">`;
            }

            // Update signal status
            if (data.status) {
                signalStatus.textContent = data.status;
                signalStatus.className = 'signal-status';
                
                if (data.status.includes('RED')) {
                    signalStatus.classList.add('red-signal');
                } else if (data.status.includes('GREEN')) {
                    signalStatus.classList.add('green-signal');
                }
            }

            // Update last announcement
            if (data.announcement) {
                lastAnnouncement.textContent = data.announcement;
            }
        };
    }

    // Start button click handler
    startBtn.addEventListener('click', function() {
        if (!isRunning) {
            isRunning = true;
            initializeWebSocket();
            startBtn.disabled = true;
            stopBtn.disabled = false;
            fetch('/start', { method: 'POST' })
                .catch(error => console.error('Error starting assistant:', error));
        }
    });

    // Stop button click handler
    stopBtn.addEventListener('click', function() {
        if (isRunning) {
            isRunning = false;
            if (socket) {
                socket.close();
            }
            startBtn.disabled = false;
            stopBtn.disabled = true;
            videoFeed.innerHTML = '';
            signalStatus.textContent = 'No Signal Detected';
            signalStatus.className = 'signal-status';
            lastAnnouncement.textContent = 'Assistant stopped';
            fetch('/stop', { method: 'POST' })
                .catch(error => console.error('Error stopping assistant:', error));
        }
    });

    // Initialize button states
    stopBtn.disabled = true;

    // Keyboard event listener for 'Q' key
    document.addEventListener('keydown', function(event) {
        if (event.key.toLowerCase() === 'q' && isRunning) {
            stopBtn.click();
        }
    });
});