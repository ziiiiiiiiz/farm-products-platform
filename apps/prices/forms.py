from django import forms
from .models import Price

class PriceForm(forms.ModelForm):
    class Meta:
        model = Price
        fields = ['product', 'record_date', 'market_price', 'wholesale_price', 'retail_price', 'remark']
        labels = {
            'product': '农产品', 'record_date': '记录日期',
            'market_price': '市场价格（元）', 'wholesale_price': '批发价格（元）',
            'retail_price': '零售价格（元）', 'remark': '备注',
        }
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'record_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'market_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'wholesale_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'retail_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
