from django import forms
from .models import Category, Product, Origin


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'status']
        labels = {'name': '分类名称', 'description': '分类描述', 'status': '状态'}
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class OriginForm(forms.ModelForm):
    class Meta:
        model = Origin
        fields = ['province', 'city', 'district', 'specialty', 'description']
        labels = {'province': '省份', 'city': '城市', 'district': '地区名称',
                   'specialty': '特色农产品', 'description': '产地介绍'}
        widgets = {
            'province': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'district': forms.TextInput(attrs={'class': 'form-control'}),
            'specialty': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'origin', 'retail_price', 'stock',
                   'unit', 'image', 'description', 'is_listed']
        labels = {
            'name': '农产品名称', 'category': '所属分类', 'origin': '产地',
            'retail_price': '零售价格（元）', 'stock': '库存数量', 'unit': '计量单位',
            'image': '产品图片', 'description': '产品描述', 'is_listed': '上架',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'origin': forms.Select(attrs={'class': 'form-select'}),
            'retail_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'unit': forms.Select(attrs={'class': 'form-select'}),
            'image': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/jpeg,image/png'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'is_listed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
