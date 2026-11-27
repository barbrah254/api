

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.products, name='products'),
    path('add-product/', views.add_product, name='add_product'),
    path('edit-product/<int:id>/', views.edit_product, name='edit_product'),
    path('delete-product/<int:id>/', views.delete_product, name='delete_product'),
    path('low-stock/', views.low_stock, name='low_stock'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('record-sale/', views.record_sale, name='record_sale'),
    path('sales-history/', views.sales_history, name='sales_history'),
    path('profit-loss/', views.profit_loss, name='profit_loss'),
    path('add-income/', views.add_income, name='add_income'),
    path('income-history/', views.income_history, name='income_history'),
]
