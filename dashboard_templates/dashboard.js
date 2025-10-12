document.addEventListener('DOMContentLoaded', function() {
    // Load data for each card
    loadUsersCount();
    loadLeadsCount();
    loadOrdersCount();
    loadAnalytics();
    loadProductsCount();
    loadNotificationsCount();
});

function loadUsersCount() {
    fetch('/admin/users/count')
        .then(res => res.json())
        .then(data => {
            document.getElementById('users-count').textContent = data.count + ' مستخدم';
        })
        .catch(err => {
            document.getElementById('users-count').textContent = 'خطأ في التحميل';
        });
}

function loadLeadsCount() {
    fetch('/admin/leads/count')
        .then(res => res.json())
        .then(data => {
            document.getElementById('leads-count').textContent = data.count + ' عميل محتمل';
        })
        .catch(err => {
            document.getElementById('leads-count').textContent = 'خطأ في التحميل';
        });
}

function loadOrdersCount() {
    fetch('/admin/orders/count')
        .then(res => res.json())
        .then(data => {
            document.getElementById('orders-count').textContent = data.count + ' طلب';
        })
        .catch(err => {
            document.getElementById('orders-count').textContent = 'خطأ في التحميل';
        });
}

function loadAnalytics() {
    fetch('/admin/analytics')
        .then(res => res.json())
        .then(data => {
            const content = document.getElementById('analytics-content');
            content.innerHTML = `
                <p>إجمالي التفاعلات: ${data.total_interactions || 0}</p>
                <p>متوسط الرضا: ${data.average_satisfaction || 0}%</p>
                <p>أكثر المنتجات طلباً: ${data.top_product || 'غير محدد'}</p>
            `;
        })
        .catch(err => {
            document.getElementById('analytics-content').textContent = 'خطأ في التحميل';
        });
}

function loadProductsCount() {
    fetch('/admin/products/count')
        .then(res => res.json())
        .then(data => {
            document.getElementById('products-count').textContent = data.count + ' منتج';
        })
        .catch(err => {
            document.getElementById('products-count').textContent = 'خطأ في التحميل';
        });
}

function loadNotificationsCount() {
    fetch('/admin/notifications/count')
        .then(res => res.json())
        .then(data => {
            document.getElementById('notifications-count').textContent = data.count + ' إشعار';
        })
        .catch(err => {
            document.getElementById('notifications-count').textContent = 'خطأ في التحميل';
        });
}
