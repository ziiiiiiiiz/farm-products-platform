from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm
from .models import User
from .decorators import admin_required


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, '注册成功，请登录。')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'欢迎回来，{user.username}！')
            if user.role == 'admin':
                return redirect('admin_index')
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'registration/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, '已退出登录。')
    return redirect('home')


@login_required
@admin_required
def admin_index(request):
    return render(request, 'admin/index.html')


@login_required
@admin_required
def user_list_view(request):
    users = User.objects.all().order_by('-created_at')
    return render(request, 'admin/user_list.html', {'users': users})


@login_required
@admin_required
def user_toggle_status(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if user.role == 'admin':
        messages.warning(request, '不能禁用管理员账号。')
    else:
        user.status = 'disabled' if user.status == 'active' else 'active'
        user.save()
        messages.success(request, f'用户 {user.username} 状态已更新。')
    return redirect('admin_users')


@login_required
@admin_required
def user_delete(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if user.role == 'admin':
        messages.warning(request, '不能删除管理员账号。')
    else:
        username = user.username
        user.delete()
        messages.success(request, f'用户 {username} 已删除。')
    return redirect('admin_users')
