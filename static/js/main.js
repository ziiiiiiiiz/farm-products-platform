document.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('.delete-confirm').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const url = this.getAttribute('href');
            Swal.fire({
                title: '确定删除？',
                text: '此操作不可恢复！',
                icon: 'warning',
                showCancelButton: true,
                confirmButtonColor: '#d33',
                cancelButtonColor: '#6c757d',
                confirmButtonText: '确认删除',
                cancelButtonText: '取消'
            }).then(result => {
                if (result.isConfirmed) window.location.href = url;
            });
        });
    });
});
