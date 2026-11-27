from django import forms
from .models import Product, Customer, Sale, Expense, Income


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'product_name',
            'category',
            'description',
            'package_size',
            'package_unit',
            'buying_price',
            'selling_price',
            'quantity',
            'low_stock_limit',
        ]


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            'customer_name',
            'phone_number',
            'email',
        ]


class SaleForm(forms.ModelForm):
    quantity_sold = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Sale
        fields = ['product', 'quantity_sold', 'payment_method']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-control'}),
            'payment_method': forms.Select(attrs={'class': 'form-control'}),
        }

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = [
            'expense_name',
            'amount',
            'description',
        ]


class IncomeForm(forms.ModelForm):
    class Meta:
        model = Income
        fields = [
            'income_name',
            'amount',
            'description',
        ]
