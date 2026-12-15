from django.shortcuts import render

from store.models import Product

def home(request):

    latest_products = Product.objects.filter(
        is_active=True
    ).order_by('-created_at')[:8]

    cheapest_products = Product.objects.filter(
        is_active=True
    ).order_by('price')[:8]

    featured_products = Product.objects.filter(
        is_active=True,
        is_featured=True
    )[:8]

    return render(request, 'home.html', {
        'latest_products': latest_products,
        'cheapest_products': cheapest_products,
        'featured_products': featured_products,
    })