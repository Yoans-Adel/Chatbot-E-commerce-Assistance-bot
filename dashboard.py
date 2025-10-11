"""
Basic Flask dashboard scaffold for company control
"""
from flask import Blueprint, render_template, request, redirect, url_for, session, jsonify
from config import DASHBOARD_CONFIG, LOGGING_CONFIG, SECURITY_CONFIG
import logging
import os

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Simple login
@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == DASHBOARD_CONFIG['admin_username'] and password == DASHBOARD_CONFIG['admin_password']:
            session['admin'] = True
            return redirect(url_for('admin.dashboard'))
        return 'Invalid credentials', 401
    return render_template('login.html')

@admin_bp.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect(url_for('admin.login'))

@admin_bp.route('/')
def dashboard():
    if not session.get('admin'):
        return redirect(url_for('admin.login'))
    return render_template('dashboard.html')

@admin_bp.route('/logs')
def view_logs():
    if not session.get('admin') or not DASHBOARD_CONFIG['allow_log_view']:
        return redirect(url_for('admin.login'))
    log_path = LOGGING_CONFIG['log_file']
    if os.path.exists(log_path):
        with open(log_path, 'r', encoding='utf-8') as f:
            logs = f.read()[-5000:]
    else:
        logs = 'No logs found.'
    return render_template('logs.html', logs=logs)

@admin_bp.route('/config', methods=['GET', 'POST'])
def edit_config():
    if not session.get('admin') or not DASHBOARD_CONFIG['allow_config_edit']:
        return redirect(url_for('admin.login'))
    # For demo: just show config
    return jsonify({
        'chatbot': 'config options here',
        'security': SECURITY_CONFIG,
        'logging': LOGGING_CONFIG
    })

# Add more endpoints for product/offer management as needed

# To use: register admin_bp in your Flask app
# app.register_blueprint(admin_bp)
