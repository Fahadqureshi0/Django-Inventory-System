from django.shortcuts import render, redirect
from .models import Product
from .forms import ProductForm

# Home View______!

def home_view(request):
    return render(request, "InventoryApp/home.html")

# Create View_____!

def product_view(request):
    form = ProductForm()
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save
            return redirect('product_list')
        return render(request, "InventoryApp/product_form.html", {"form":form})


# Read View_____!

def read_products(request):
    products = Product.objects.all()
    return render(request, "InventoryApp/product_list.html", {"products":products})


# Update View______!

def product_update(request, product_id):
   product= Product.objects.get(product_id=product_id)
   form = ProductForm()
   if request.method == "POST":
       form = ProductForm(request.POST, instance=product)
       if form.is_valid:
           form.save()
           return redirect('product_list')
       return render(request, "InventoryApp/product_form.html", {"form":form})

# Delete Product______!

def product_delete(request, product_id):
    product = Product.objects.get(product_id=product_id)
    if request.method == "POST":
        product.delete()
        return redirect('product_delete')
    return render(request, "InventoryApp/product_confirm_delete.html", {"product":product})



