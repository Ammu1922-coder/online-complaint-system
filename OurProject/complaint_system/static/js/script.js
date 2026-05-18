// Dynamic status update for admin dashboard
document.addEventListener('DOMContentLoaded', function() {
    const statusSelects = document.querySelectorAll('.status-select');
    
    statusSelects.forEach(select => {
        select.addEventListener('change', function() {
            const complaintId = this.dataset.id;
            const newStatus = this.value;
            
            fetch(`/update-status/${complaintId}/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                    'X-CSRFToken': getCookie('csrftoken')
                },
                body: `status=${newStatus}`
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    // Update badge
                    const badge = this.closest('td').querySelector('.badge');
                    if (badge) {
                        badge.textContent = data.status;
                        badge.className = `badge bg-${data.status.toLowerCase().replace(' ', '-')}`;
                    }
                } else {
                    alert('Error updating status');
                    this.value = this.dataset.originalValue || 'Pending'; // Revert
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Error updating status');
            });
        });
    });

    // Delete confirmation (basic)
    const deleteBtns = document.querySelectorAll('.delete-btn');
    deleteBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            if (confirm('Are you sure you want to delete this complaint?')) {
                // Implement delete logic if needed
                const complaintId = this.dataset.id;
                // For now, redirect to delete view if needed
            }
        });
    });

    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
});
