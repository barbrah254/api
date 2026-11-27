from django.db.models import DecimalField, ExpressionWrapper, F, Sum
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.utils import timezone

from .forms import ProductForm, SaleForm, IncomeForm
from .models import Product, Sale, Expense, Income


def home(request):
    return render(request, 'home.html')


def products(request):
    all_products = Product.objects.all()

    selected_category = request.GET.get('category')
    search_query = request.GET.get('search', '')

    if selected_category:
        all_products = all_products.filter(category=selected_category)

    if search_query:
        all_products = all_products.filter(
            product_name__icontains=search_query
        )

    context = {
        'products': all_products,
        'categories': Product.CATEGORY_CHOICES,
        'selected_category': selected_category,
        'search_query': search_query,
    }

    return render(request, 'products.html', context)


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('products')
    else:
        form = ProductForm()

    return render(request, 'add_product.html', {'form': form})
def edit_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)

        if form.is_valid():
            form.save()
            return redirect('products')

    else:
        form = ProductForm(instance=product)

    return render(request, 'edit_product.html', {'form': form})

@require_POST
def delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect('products')

def low_stock(request):
    products = Product.objects.filter(quantity__lte=F('low_stock_limit'))

    return render(request, 'low_stock.html', {'products': products})

def dashboard(request):
    total_products = Product.objects.count()

    low_stock_count = Product.objects.filter(
        quantity__lte=F('low_stock_limit')
    ).count()
    total_sales = Sale.objects.aggregate(
        total=Sum('total_amount')
    )['total'] or 0
    total_other_income = Income.objects.aggregate(
        total=Sum('amount')
    )['total'] or 0
    total_items_sold = Sale.objects.aggregate(
        total=Sum('quantity_sold')
    )['total'] or 0

    today = timezone.now().date()

    today_sales = Sale.objects.filter(
        date_sold__date=today
    ).aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    inventory_value = Product.objects.aggregate(
        total_value=Sum(
            ExpressionWrapper(
                F('buying_price') * F('quantity'),
                output_field=DecimalField(
                    max_digits=12,
                    decimal_places=2
                )
            )
        )
    )['total_value'] or 0

    recent_products = Product.objects.order_by('-date_added')[:5]

    context = {
        'total_products': total_products,
        'low_stock_count': low_stock_count,
        'inventory_value': inventory_value,
        'recent_products': recent_products,
        'total_sales': total_sales,
        'total_other_income': total_other_income,
        'total_items_sold': total_items_sold,
        'today_sales': today_sales,
    }

    return render(request, 'dashboard.html', context)

def record_sale(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                sale = form.save(commit=False)

                product = Product.objects.select_for_update().get(
                    id=sale.product.id
                )

                quantity = sale.quantity_sold

                if quantity <= product.quantity:
                    sale.cost_price_at_sale = product.buying_price
                    sale.total_amount = product.selling_price * quantity
                    sale.save()

                    product.quantity -= quantity
                    product.save(update_fields=['quantity'])

                    return redirect('products')

                else:
                    form.add_error(
                        'quantity_sold',
                        f'Not enough stock available. Only {product.quantity} available.'
                    )

    else:
        form = SaleForm()

    return render(request, 'record_sale.html', {'form': form})

def sales_history(request):
    sales = Sale.objects.all().order_by('-date_sold')

    return render(request, 'sales_history.html', {'sales': sales})

def profit_loss(request):
    total_sales = Sale.objects.aggregate(
        total=Sum('total_amount')
    )['total'] or 0
    total_other_income = Income.objects.aggregate(
        total=Sum('amount')
    )['total'] or 0

    total_cost = Sale.objects.aggregate(
        total=Sum(
            ExpressionWrapper(
                F('cost_price_at_sale') * F('quantity_sold'),
                output_field=DecimalField(
                    max_digits=12,
                    decimal_places=2
                )
            )
        )
    )['total'] or 0

    total_expenses = Expense.objects.aggregate(
        total=Sum('amount')
    )['total'] or 0

    gross_profit = total_sales - total_cost
    net_profit = gross_profit + total_other_income - total_expenses

    context = {
        'total_sales': total_sales,
        'total_other_income': total_other_income,
        'total_cost': total_cost,
        'gross_profit': gross_profit,
        'total_expenses': total_expenses,
        'net_profit': net_profit,
    }

    return render(request, 'profit_loss.html', context)

def add_income(request):
    if request.method == 'POST':
        form = IncomeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('add_income')

    else:
        form = IncomeForm()

    return render(request, 'add_income.html', {'form': form})

def income_history(request):
    incomes = Income.objects.all().order_by('-date_added')

    return render(request, 'income_history.html', {
        'incomes': incomes
    })


# Create your views here.

