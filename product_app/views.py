from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .forms import ProductForm
from .models import Product
from django.shortcuts import get_object_or_404


# Login Page
def admin_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')


# Dashboard
def dashboard(request):
    return render(request, 'dashboard.html')


# Add Product
def add_product(request):

    form = ProductForm()

    if request.method == 'POST':

        form = ProductForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect('products')

    return render(
        request,
        'add_product.html',
        {'form': form}
    )


# Product List
def products(request):

    data = Product.objects.all()

    return render(
        request,
        'product_list.html',
        {'products': data}
    )


def update_product(request, id):

    product = get_object_or_404(Product, id=id)

    form = ProductForm(instance=product)

    if request.method == 'POST':

        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )

        if form.is_valid():
            form.save()

            return redirect('products')

    return render(
        request,
        'add_product.html',
        {'form': form}
    )

def delete_product(request, id):

    product = get_object_or_404(Product, id=id)

    product.delete()

    return redirect('products')