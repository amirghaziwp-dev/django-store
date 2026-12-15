from .models import Like, CartItem


def shopping(request):
    if not request.user.is_authenticated:
        return {}
    items = CartItem.objects.filter(user=request.user)
    return {
        'cart_count': sum(item.quantity for item in items),
        'liked_ids': list(Like.objects.filter(user=request.user).values_list('product_id', flat=True)),
    }
