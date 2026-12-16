from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm


# Display all products
def product_list(request):
    products = Product.objects.all()
    return render(request, 'home/product_list.html',
                  {'products': products})


# Add product
def product_create(request):
    form = ProductForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('product_list')

    return render(request, 'home/product_form.html',
                  {'form': form})


# Update product
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, instance=product)

    if form.is_valid():
        form.save()
        return redirect('product_list')

    return render(request, 'home/product_form.html',
                  {'form': form})


# Delete product
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'home/product_confirm_delete.html',
                  {'product': product})
    from django.shortcuts import render

def product_list(request):
    return render(request, 'home/product_list.html')