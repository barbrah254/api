from django.shortcuts import redirect, render, get_object_or_404

from .forms import ProductForm
from .models import Product

def home(request):
    return render(request, 'home.html')

def products(request):
    all_products = Product.objects.all()
    return render(request, 'products.html', {'products': all_products})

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

def delete_product(request, id):
    product = Product.objects.get(id=id)
    product.delete()
    return redirect('products')





# Create your views here.

