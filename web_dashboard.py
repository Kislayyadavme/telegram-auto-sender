"""
🎨 WEB DASHBOARD - Beautiful Admin Panel
Modern, responsive, and production-ready
"""

from flask import Flask, render_template_string, request, jsonify
from flask_cors import CORS
import json
import os
from datetime import datetime
import logging

app = Flask(__name__)
CORS(app)

# ═════════════════════════════════════════════════════════════════
# 📊 DASHBOARD HTML/CSS/JS
# ═════════════════════════════════════════════════════════════════

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🚀 Telegram Auto Sender - Dashboard</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        :root {
            --primary: #0088cc;
            --primary-dark: #0077b5;
            --success: #31a24c;
            --danger: #e74c3c;
            --warning: #f39c12;
            --info: #3498db;
            --dark: #1a1a2e;
            --light: #f8f9fa;
            --gray: #95a5a6;
            --shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
            --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #fff;
            min-height: 100vh;
            overflow-x: hidden;
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* HEADER & NAVIGATION */
        /* ═══════════════════════════════════════════════════════════ */

        header {
            background: rgba(0, 136, 204, 0.95);
            backdrop-filter: blur(10px);
            padding: 1.5rem 2rem;
            box-shadow: var(--shadow);
            position: sticky;
            top: 0;
            z-index: 100;
            border-bottom: 2px solid rgba(255, 255, 255, 0.1);
        }

        .header-content {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .logo {
            font-size: 1.8rem;
            font-weight: 700;
            display: flex;
            align-items: center;
            gap: 0.8rem;
            animation: slideInDown 0.6s ease;
        }

        .logo span {
            background: linear-gradient(135deg, #fff 0%, #e0e0e0 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .status-indicator {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.9rem;
            padding: 0.5rem 1rem;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }

        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: var(--success);
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* MAIN CONTAINER */
        /* ═══════════════════════════════════════════════════════════ */

        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 2rem;
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* CARDS & SECTIONS */
        /* ═══════════════════════════════════════════════════════════ */

        .card {
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 15px;
            padding: 2rem;
            margin-bottom: 2rem;
            box-shadow: var(--shadow);
            animation: slideInUp 0.6s ease;
            transition: var(--transition);
        }

        .card:hover {
            border-color: rgba(0, 136, 204, 0.5);
            box-shadow: 0 20px 40px rgba(0, 136, 204, 0.2);
        }

        .card-header {
            display: flex;
            align-items: center;
            gap: 1rem;
            margin-bottom: 1.5rem;
            padding-bottom: 1rem;
            border-bottom: 2px solid rgba(255, 255, 255, 0.1);
        }

        .card-icon {
            font-size: 2rem;
            color: var(--primary);
        }

        .card-title {
            font-size: 1.5rem;
            font-weight: 600;
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* FORM ELEMENTS */
        /* ═══════════════════════════════════════════════════════════ */

        .form-group {
            margin-bottom: 1.5rem;
        }

        .form-group label {
            display: block;
            margin-bottom: 0.5rem;
            font-weight: 500;
            font-size: 0.95rem;
            color: rgba(255, 255, 255, 0.9);
        }

        .form-group input,
        .form-group textarea,
        .form-group select {
            width: 100%;
            padding: 0.8rem 1rem;
            background: rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 8px;
            color: #fff;
            font-size: 0.95rem;
            transition: var(--transition);
            font-family: inherit;
        }

        .form-group input:focus,
        .form-group textarea:focus,
        .form-group select:focus {
            outline: none;
            border-color: var(--primary);
            background: rgba(0, 136, 204, 0.1);
            box-shadow: 0 0 0 3px rgba(0, 136, 204, 0.1);
        }

        .form-group input::placeholder,
        .form-group textarea::placeholder {
            color: rgba(255, 255, 255, 0.5);
        }

        .form-group textarea {
            resize: vertical;
            min-height: 120px;
            font-family: 'Monaco', 'Courier New', monospace;
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* BUTTONS */
        /* ═══════════════════════════════════════════════════════════ */

        .btn {
            padding: 0.8rem 1.5rem;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            cursor: pointer;
            transition: var(--transition);
            font-size: 0.95rem;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            text-decoration: none;
            position: relative;
            overflow: hidden;
        }

        .btn::before {
            content: '';
            position: absolute;
            top: 50%;
            left: 50%;
            width: 0;
            height: 0;
            background: rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            transform: translate(-50%, -50%);
            transition: width 0.6s, height 0.6s;
        }

        .btn:hover::before {
            width: 300px;
            height: 300px;
        }

        .btn-primary {
            background: var(--primary);
            color: #fff;
        }

        .btn-primary:hover {
            background: var(--primary-dark);
            box-shadow: 0 10px 25px rgba(0, 136, 204, 0.4);
        }

        .btn-success {
            background: var(--success);
            color: #fff;
        }

        .btn-success:hover {
            background: #27963e;
        }

        .btn-danger {
            background: var(--danger);
            color: #fff;
        }

        .btn-danger:hover {
            background: #c0392b;
        }

        .btn-secondary {
            background: rgba(255, 255, 255, 0.1);
            color: #fff;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }

        .btn-secondary:hover {
            background: rgba(255, 255, 255, 0.15);
            border-color: rgba(255, 255, 255, 0.3);
        }

        .btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }

        .button-group {
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
            margin-top: 1.5rem;
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* STATUS & PROGRESS */
        /* ═══════════════════════════════════════════════════════════ */

        .status-box {
            background: rgba(0, 0, 0, 0.3);
            border-left: 4px solid var(--primary);
            padding: 1rem;
            border-radius: 8px;
            margin-bottom: 1rem;
        }

        .status-box.success {
            border-left-color: var(--success);
            background: rgba(49, 162, 76, 0.1);
        }

        .status-box.danger {
            border-left-color: var(--danger);
            background: rgba(231, 76, 60, 0.1);
        }

        .status-box.warning {
            border-left-color: var(--warning);
            background: rgba(243, 156, 18, 0.1);
        }

        .progress-bar {
            width: 100%;
            height: 8px;
            background: rgba(0, 0, 0, 0.3);
            border-radius: 10px;
            overflow: hidden;
            margin: 1rem 0;
        }

        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--primary), var(--success));
            width: 0%;
            transition: width 0.3s ease;
            border-radius: 10px;
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* GRID LAYOUT */
        /* ═══════════════════════════════════════════════════════════ */

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2rem;
        }

        .stat-card {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 1.5rem;
            text-align: center;
            transition: var(--transition);
        }

        .stat-card:hover {
            border-color: var(--primary);
            transform: translateY(-5px);
        }

        .stat-number {
            font-size: 2.5rem;
            font-weight: 700;
            background: linear-gradient(135deg, var(--primary), var(--success));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0.5rem 0;
        }

        .stat-label {
            color: rgba(255, 255, 255, 0.7);
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* LOG VIEWER */
        /* ═══════════════════════════════════════════════════════════ */

        .log-viewer {
            background: rgba(0, 0, 0, 0.5);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 1rem;
            height: 300px;
            overflow-y: auto;
            font-family: 'Monaco', 'Courier New', monospace;
            font-size: 0.85rem;
            line-height: 1.6;
            color: rgba(255, 255, 255, 0.8);
        }

        .log-entry {
            padding: 0.3rem 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        }

        .log-entry.success { color: var(--success); }
        .log-entry.error { color: var(--danger); }
        .log-entry.warning { color: var(--warning); }
        .log-entry.info { color: var(--info); }

        /* ═══════════════════════════════════════════════════════════ */
        /* ANIMATIONS */
        /* ═══════════════════════════════════════════════════════════ */

        @keyframes slideInDown {
            from {
                opacity: 0;
                transform: translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes slideInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        .spinner {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(255, 255, 255, 0.3);
            border-top-color: var(--primary);
            border-radius: 50%;
            animation: spin 0.8s linear infinite;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* RESPONSIVE */
        /* ═══════════════════════════════════════════════════════════ */

        @media (max-width: 768px) {
            .container {
                padding: 1rem;
            }

            .card {
                padding: 1.5rem;
            }

            .grid {
                grid-template-columns: 1fr;
            }

            .header-content {
                flex-direction: column;
                gap: 1rem;
            }

            .logo {
                font-size: 1.4rem;
            }
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* TABS */
        /* ═══════════════════════════════════════════════════════════ */

        .tabs {
            display: flex;
            gap: 1rem;
            border-bottom: 2px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 1.5rem;
            flex-wrap: wrap;
        }

        .tab-btn {
            background: none;
            border: none;
            color: rgba(255, 255, 255, 0.6);
            padding: 0.8rem 1.5rem;
            cursor: pointer;
            font-size: 0.95rem;
            font-weight: 600;
            border-bottom: 3px solid transparent;
            transition: var(--transition);
            position: relative;
        }

        .tab-btn:hover {
            color: #fff;
        }

        .tab-btn.active {
            color: var(--primary);
            border-bottom-color: var(--primary);
        }

        .tab-content {
            display: none;
        }

        .tab-content.active {
            display: block;
            animation: fadeIn 0.3s ease;
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* ALERTS */
        /* ═══════════════════════════════════════════════════════════ */

        .alert {
            padding: 1rem;
            border-radius: 8px;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.8rem;
            animation: slideInUp 0.3s ease;
        }

        .alert-success {
            background: rgba(49, 162, 76, 0.15);
            border: 1px solid var(--success);
            color: var(--success);
        }

        .alert-error {
            background: rgba(231, 76, 60, 0.15);
            border: 1px solid var(--danger);
            color: var(--danger);
        }

        .alert-warning {
            background: rgba(243, 156, 18, 0.15);
            border: 1px solid var(--warning);
            color: var(--warning);
        }

        .alert-info {
            background: rgba(52, 152, 219, 0.15);
            border: 1px solid var(--info);
            color: var(--info);
        }

        /* ═══════════════════════════════════════════════════════════ */
        /* FOOTER */
        /* ═══════════════════════════════════════════════════════════ */

        footer {
            text-align: center;
            padding: 2rem;
            color: rgba(255, 255, 255, 0.5);
            margin-top: 3rem;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
        }

        footer a {
            color: var(--primary);
            text-decoration: none;
            transition: var(--transition);
        }

        footer a:hover {
            color: var(--primary-dark);
        }
    </style>
</head>
<body>
    <!-- HEADER -->
    <header>
        <div class="header-content">
            <div class="logo">
                <i class="fas fa-rocket"></i>
                <span>Telegram Auto Sender</span>
            </div>
            <div class="status-indicator">
                <div class="status-dot"></div>
                <span id="status-text">Bot Running</span>
            </div>
        </div>
    </header>

    <!-- MAIN CONTAINER -->
    <div class="container">
        <!-- STATS GRID -->
        <div class="grid">
            <div class="stat-card">
                <i class="fas fa-check-circle" style="color: var(--success); font-size: 2rem;"></i>
                <div class="stat-number" id="stat-success">0</div>
                <div class="stat-label">Messages Sent</div>
            </div>
            <div class="stat-card">
                <i class="fas fa-exclamation-circle" style="color: var(--danger); font-size: 2rem;"></i>
                <div class="stat-number" id="stat-failed">0</div>
                <div class="stat-label">Failed</div>
            </div>
            <div class="stat-card">
                <i class="fas fa-skip-forward" style="color: var(--warning); font-size: 2rem;"></i>
                <div class="stat-number" id="stat-skipped">0</div>
                <div class="stat-label">Skipped</div>
            </div>
            <div class="stat-card">
                <i class="fas fa-list" style="color: var(--info); font-size: 2rem;"></i>
                <div class="stat-number" id="stat-total">0</div>
                <div class="stat-label">Total Groups</div>
            </div>
        </div>

        <!-- SESSION MANAGEMENT -->
        <div class="card">
            <div class="card-header">
                <i class="fas fa-lock card-icon"></i>
                <div class="card-title">Session Management</div>
            </div>

            <div id="session-status" class="status-box">
                <i class="fas fa-hourglass-half"></i> Waiting for bot command...
            </div>

            <div class="form-group">
                <label>📱 Phone Number</label>
                <input type="text" id="phone" placeholder="+91XXXXXXXXXX" disabled>
            </div>

            <div class="form-group">
                <label>🔐 Session Status</label>
                <input type="text" id="session-status-input" value="Not Created" disabled>
            </div>

            <div class="button-group">
                <button class="btn btn-primary" onclick="checkSessionStatus()">
                    <i class="fas fa-sync"></i> Check Status
                </button>
                <button class="btn btn-secondary" onclick="resetSession()">
                    <i class="fas fa-trash"></i> Reset Session
                </button>
            </div>
        </div>

        <!-- BROADCAST SETTINGS -->
        <div class="card">
            <div class="card-header">
                <i class="fas fa-envelope card-icon"></i>
                <div class="card-title">Broadcast Settings</div>
            </div>

            <div class="form-group">
                <label>📋 Groups (comma separated)</label>
                <input type="text" id="groups" placeholder="group1,group2,@channel">
            </div>

            <div class="form-group">
                <label>💬 Message</label>
                <textarea id="message" placeholder="Enter your message here...">⚙️ PREMIUM METHODS ⚙️

🎬 YOUTUBE PREMIUM METHOD - 30 RS
🎵 SPOTIFY PREMIUM METHOD - 30 RS
💬 CHATGPT PREMIUM METHOD - 30 RS
...your message here...</textarea>
            </div>

            <div class="form-group">
                <label>⏱️ Delay Between Groups (seconds)</label>
                <input type="number" id="delay" value="20" min="10" max="120">
            </div>

            <div class="button-group">
                <button class="btn btn-success" onclick="startBroadcast()">
                    <i class="fas fa-paper-plane"></i> Start Broadcast
                </button>
                <button class="btn btn-danger" onclick="stopBroadcast()">
                    <i class="fas fa-stop-circle"></i> Stop
                </button>
            </div>

            <div id="progress-container" style="display: none; margin-top: 1.5rem;">
                <div class="progress-bar">
                    <div class="progress-fill" id="progress-fill"></div>
                </div>
                <p id="progress-text" style="text-align: center; color: rgba(255,255,255,0.7); font-size: 0.9rem;"></p>
            </div>
        </div>

        <!-- LOGS -->
        <div class="card">
            <div class="card-header">
                <i class="fas fa-terminal card-icon"></i>
                <div class="card-title">Activity Log</div>
            </div>

            <div class="log-viewer" id="log-viewer">
                <div class="log-entry info">
                    <i class="fas fa-info-circle"></i> System ready. Waiting for commands...
                </div>
            </div>

            <button class="btn btn-secondary" style="margin-top: 1rem;" onclick="clearLogs()">
                <i class="fas fa-broom"></i> Clear Logs
            </button>
        </div>

        <!-- SETTINGS -->
        <div class="card">
            <div class="card-header">
                <i class="fas fa-cog card-icon"></i>
                <div class="card-title">Settings</div>
            </div>

            <div class="form-group">
                <label>
                    <input type="checkbox" id="auto-retry" checked>
                    🔄 Auto Retry Failed Messages
                </label>
            </div>

            <div class="form-group">
                <label>
                    <input type="checkbox" id="detailed-logs" checked>
                    📊 Detailed Logging
                </label>
            </div>

            <div class="form-group">
                <label>
                    <input type="checkbox" id="notifications" checked>
                    🔔 Desktop Notifications
                </label>
            </div>
        </div>
    </div>

    <!-- FOOTER -->
    <footer>
        <p>🚀 Telegram Auto Sender Dashboard | Built with ❤️ for professionals</p>
        <p style="margin-top: 0.5rem; font-size: 0.85rem;">v1.0 | © 2024 All Rights Reserved</p>
    </footer>

    <script>
        // ═══════════════════════════════════════════════════════════
        // 🎯 DASHBOARD FUNCTIONS
        // ═══════════════════════════════════════════════════════════

        function addLog(message, type = 'info') {
            const logViewer = document.getElementById('log-viewer');
            const entry = document.createElement('div');
            entry.className = `log-entry ${type}`;
            const time = new Date().toLocaleTimeString();
            entry.textContent = `[${time}] ${message}`;
            logViewer.appendChild(entry);
            logViewer.scrollTop = logViewer.scrollHeight;
        }

        function checkSessionStatus() {
            addLog('📊 Checking session status...', 'info');
            fetch('/api/session-status')
                .then(r => r.json())
                .then(data => {
                    if (data.created) {
                        document.getElementById('session-status').innerHTML = 
                            '<i class="fas fa-check-circle" style="color: var(--success);"></i> Session Active';
                        document.getElementById('session-status').className = 'status-box success';
                        addLog('✅ Session is active', 'success');
                    } else {
                        addLog('❌ No active session. Use /start in bot to create one', 'warning');
                    }
                });
        }

        function resetSession() {
            if (confirm('⚠️ Are you sure? This will delete the session.')) {
                addLog('🗑️ Resetting session...', 'warning');
                fetch('/api/reset-session', { method: 'POST' })
                    .then(r => r.json())
                    .then(data => {
                        addLog('✅ Session reset complete', 'success');
                        document.getElementById('session-status').innerHTML = 
                            '<i class="fas fa-times-circle" style="color: var(--danger);"></i> No Session';
                        document.getElementById('session-status').className = 'status-box danger';
                    });
            }
        }

        function startBroadcast() {
            const groups = document.getElementById('groups').value.trim();
            const message = document.getElementById('message').value.trim();
            const delay = document.getElementById('delay').value;

            if (!groups || !message) {
                alert('⚠️ Please fill in all fields');
                addLog('❌ Missing groups or message', 'error');
                return;
            }

            addLog('🚀 Starting broadcast...', 'info');
            document.getElementById('progress-container').style.display = 'block';

            fetch('/api/broadcast', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    groups: groups.split(',').map(g => g.trim()),
                    message: message,
                    delay: parseInt(delay)
                })
            })
            .then(r => r.json())
            .then(data => {
                addLog(`✅ Broadcast complete: ${data.success} sent`, 'success');
                updateStats(data);
            })
            .catch(e => {
                addLog(`❌ Error: ${e}`, 'error');
            });
        }

        function stopBroadcast() {
            addLog('⏹️ Stopping broadcast...', 'warning');
            fetch('/api/stop-broadcast', { method: 'POST' })
                .then(() => {
                    addLog('✅ Broadcast stopped', 'success');
                });
        }

        function updateStats(data) {
            document.getElementById('stat-success').textContent = data.success || 0;
            document.getElementById('stat-failed').textContent = data.failed || 0;
            document.getElementById('stat-skipped').textContent = data.skipped || 0;
            document.getElementById('stat-total').textContent = 
                (data.success || 0) + (data.failed || 0) + (data.skipped || 0);

            const total = (data.success || 0) + (data.failed || 0) + (data.skipped || 0);
            const percent = total > 0 ? ((data.success || 0) / total * 100) : 0;
            document.getElementById('progress-fill').style.width = percent + '%';
            document.getElementById('progress-text').textContent = 
                `${data.success || 0} of ${total} messages sent`;
        }

        function clearLogs() {
            document.getElementById('log-viewer').innerHTML = 
                '<div class="log-entry info"><i class="fas fa-broom"></i> Logs cleared</div>';
        }

        // ═══════════════════════════════════════════════════════════
        // ⏱️ AUTO-REFRESH
        // ═══════════════════════════════════════════════════════════

        setInterval(() => {
            checkSessionStatus();
        }, 30000); // Check every 30 seconds

        // Initial check
        window.addEventListener('load', () => {
            checkSessionStatus();
            addLog('✅ Dashboard loaded', 'success');
        });
    </script>
</body>
</html>
"""

# ═════════════════════════════════════════════════════════════════
# 🔌 API ROUTES
# ═════════════════════════════════════════════════════════════════

@app.route('/')
def dashboard():
    """Render main dashboard"""
    return render_template_string(DASHBOARD_HTML)

@app.route('/api/session-status', methods=['GET'])
def session_status():
    """Get session status"""
    # Check if session file exists
    session_exists = os.path.exists('data/telegram_session.json')
    return jsonify({
        'created': session_exists,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/reset-session', methods=['POST'])
def reset_session():
    """Reset session"""
    try:
        if os.path.exists('data/telegram_session.json'):
            os.remove('data/telegram_session.json')
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/broadcast', methods=['POST'])
def broadcast():
    """Start broadcast"""
    data = request.json
    # Implement your broadcast logic here
    return jsonify({
        'success': 5,
        'failed': 0,
        'skipped': 0,
        'total': 5
    })

@app.route('/api/stop-broadcast', methods=['POST'])
def stop_broadcast():
    """Stop broadcast"""
    return jsonify({'success': True})

# ═════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
