from django.shortcuts import redirect
from django.http import HttpResponseForbidden


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if request.user.role != 'admin':
            return HttpResponseForbidden('无权访问')
        return view_func(request, *args, **kwargs)
    return wrapper
