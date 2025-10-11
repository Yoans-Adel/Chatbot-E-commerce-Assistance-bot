document.addEventListener('DOMContentLoaded', function() {
    // Example: Load analytics data
    fetch('/admin/analytics')
        .then(res => res.json())
        .then(data => {
            const content = document.getElementById('dashboard-content');
            content.innerHTML = `<h4>تحليلات المستخدمين</h4><pre>${JSON.stringify(data, null, 2)}</pre>`;
        });
});
