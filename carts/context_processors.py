from carts.models import Cart, CartItem
from carts.views import _cart_id

def counter(r):
    cart_count = 0
    if 'admin' in r.path:
        return {}

    try:
        if r.user.is_authenticated:
            cart_items = CartItem.objects.filter(user=r.user, is_active=True)
        else:
            cart = Cart.objects.get(cart_id=_cart_id(r)) 
            cart_items = CartItem.objects.filter(cart=cart, is_active=True)

        for cart_item in cart_items:
            cart_count += cart_item.quantity
    except Cart.DoesNotExist:
        cart_count = 0

    return dict(cart_count=cart_count)
