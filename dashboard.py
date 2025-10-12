"""
Basic Flask dashboard scaffold for company control
"""
from flask import Blueprint, render_template, request, redirect, url_for, session, jsonify
from config import DASHBOARD_CONFIG, LOGGING_CONFIG, SECURITY_CONFIG
import logging
import os

admin_bp = Blueprint('admin', __name__, url_prefix='/admin', template_folder='dashboard_templates')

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

@admin_bp.route('/analytics')
def analytics():
    if not session.get('admin'):
        return redirect(url_for('admin.login'))
    from analytics import Analytics
    analytics_obj = Analytics()
    user_stats = analytics_obj.get_user_query_stats()
    sales_stats = analytics_obj.get_sales_stats()
    data = {
        'total_interactions': user_stats.get('total_queries', 0),
        'average_satisfaction': 85,  # Placeholder
        'top_product': sales_stats.get('top_product', 'غير محدد')
    }
    return jsonify(data)

@admin_bp.route('/users/count')
def users_count():
    if not session.get('admin'):
        return redirect(url_for('admin.login'))
    # Placeholder: count users from data/users.json or something
    import os
    if os.path.exists('data/users.json'):
        import json
        with open('data/users.json', 'r', encoding='utf-8') as f:
            users = json.load(f)
        count = len(users)
    else:
        count = 0
    return jsonify({'count': count})

@admin_bp.route('/leads/count')
def leads_count():
    if not session.get('admin'):
        return redirect(url_for('admin.login'))
    import os
    if os.path.exists('data/leads.json'):
        import json
        with open('data/leads.json', 'r', encoding='utf-8') as f:
            leads = json.load(f)
        count = len(leads)
    else:
        count = 0
    return jsonify({'count': count})

@admin_bp.route('/orders/count')
def orders_count():
    if not session.get('admin'):
        return redirect(url_for('admin.login'))
    import os
    if os.path.exists('data/orders.json'):
        import json
        with open('data/orders.json', 'r', encoding='utf-8') as f:
            orders = json.load(f)
        count = len(orders)
    else:
        count = 0
    return jsonify({'count': count})

@admin_bp.route('/products/count')
def products_count():
    if not session.get('admin'):
        return redirect(url_for('admin.login'))
    import os
    if os.path.exists('data/products.json'):
        import json
        with open('data/products.json', 'r', encoding='utf-8') as f:
            products = json.load(f)
        count = len(products)
    else:
        count = 0
    return jsonify({'count': count})

@admin_bp.route('/notifications/count')
def notifications_count():
    if not session.get('admin'):
        return redirect(url_for('admin.login'))
    # Placeholder
    count = 5  # Assume some notifications
    return jsonify({'count': count})

# Add more endpoints for product/offer management as needed
