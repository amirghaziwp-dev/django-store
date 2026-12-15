from django.contrib import messages
from django.http import JsonResponse
from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from store.models import Product
from .models import Like, CartItem, Comment


def result(request, product, message, error=False, **data):
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'message': message, 'error': error, **data})
    messages.add_message(request, messages.ERROR if error else messages.SUCCESS, message)
    page = request.META.get('HTTP_REFERER')
    if url_has_allowed_host_and_scheme(page, {request.get_host()}):
        return redirect(page)
    return redirect('store:product_detail', pk=product.pk)


@login_required
def likes(request):
    products = Product.objects.filter(like__user=request.user, is_active=True).order_by('-like__id')
    return render(request, 'likes.html', {'products': products})


@login_required
@require_POST
def like(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    entry, created = Like.objects.get_or_create(user=request.user, product=product)
    if not created:
        entry.delete()
    message = 'به علاقه‌مندی‌ها اضافه شد.' if created else 'از علاقه‌مندی‌ها حذف شد.'
    return result(request, product, message, liked=created, count=product.like_set.count())


@login_required
def cart(request):
    items = CartItem.objects.filter(user=request.user).select_related('product').order_by('-id')
    total = sum(item.subtotal for item in items)
    return render(request, 'cart.html', {'items': items, 'total': total})


@login_required
@require_POST
def change_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    item = CartItem.objects.filter(user=request.user, product=product).first()
    action = request.POST.get('action', 'add')
    if action == 'remove' and item:
        item.delete()
    elif action == 'minus' and item:
        if item.quantity == 1:
            item.delete()
        else:
            item.quantity -= 1
            item.save()
    elif action == 'add':
        if not product.is_active or not product.stock or (item and item.quantity >= product.stock):
            return result(request, product, 'موجودی کافی نیست.', error=True)
        elif item:
            item.quantity += 1
            item.save()
        else:
            CartItem.objects.create(user=request.user, product=product)
    count = sum(row.quantity for row in CartItem.objects.filter(user=request.user))
    message = 'به سبد خرید اضافه شد.' if action == 'add' else 'سبد خرید به‌روز شد.'
    return result(request, product, message, cart_count=count)


@login_required
def comments(request):
    entries = Comment.objects.filter(user=request.user, product__is_active=True).select_related('product').order_by('-id')
    return render(request, 'comments.html', {'comments': entries})


@login_required
@require_POST
def add_comment(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    text = request.POST.get('text', '').strip()
    if text and len(text) <= 1000:
        Comment.objects.create(user=request.user, product=product, text=text)
        return result(request, product, 'دیدگاه ثبت شد.')
    return result(request, product, 'متن دیدگاه باید بین ۱ تا ۱۰۰۰ نویسه باشد.', error=True)
