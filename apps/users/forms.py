from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='邮箱')
    real_name = forms.CharField(max_length=50, required=True, label='真实姓名')
    phone = forms.CharField(max_length=20, required=True, label='手机号')

    class Meta:
        model = User
        fields = ['username', 'email', 'real_name', 'phone', 'password1', 'password2']
        labels = {'username': '用户名'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = '用户名'
        self.fields['password'].label = '密码'
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
