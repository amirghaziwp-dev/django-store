from django.shortcuts import render, get_object_or_404


from .models import Product


def catalog(request):
    products = Product.objects.filter(is_active=True)

    return render(request, 'catalog.html', {
        'products': products
    })

def product_detail(request, pk):
    product = get_object_or_404(
        Product,
        pk=pk,
        is_active=True
    )

    return render(request, 'product-details.html', {
        'product': product
    })