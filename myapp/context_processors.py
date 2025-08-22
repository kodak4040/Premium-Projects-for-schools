from .models import Order, Cart


def cart_item_count(request):
    if request.user.is_authenticated:
        try:
            order = Order.objects.get(myuser=request.user, ordered=False)
            cart_count = Cart.objects.filter(myorder=order).count()
        except Order.DoesNotExist:
            cart_count = 0
    else:
        cart_count = 0
    return {'cart_item_count': cart_count}
    