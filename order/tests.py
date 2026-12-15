from django.contrib.auth.models import User
from django.test import TestCase
from store.models import Product
from .models import Like, CartItem, Comment


class OrderTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('student')
        self.client.force_login(self.user)
        self.product = Product.objects.create(name='Demo', price=500, stock=2)

    def url(self, action):
        return f'/order/{action}/{self.product.pk}'

    def test_like(self):
        self.client.post(self.url('like'))
        self.assertContains(self.client.get('/order/like'), 'Demo')
        self.client.post(self.url('like'))
        self.assertFalse(Like.objects.exists())

    def test_cart(self):
        for i in range(3):
            self.client.post(self.url('cart'))
        self.assertEqual(CartItem.objects.get().quantity, 2)
        self.assertEqual(self.client.get('/order/cart').context['total'], 1000)
        self.client.post(self.url('cart'), {'action': 'minus'})
        self.assertEqual(CartItem.objects.get().quantity, 1)
        self.client.post(self.url('cart'), {'action': 'remove'})
        self.assertFalse(CartItem.objects.exists())

    def test_comment(self):
        for text in ['  ', 'نظر اول', 'نظر دوم']:
            self.client.post(self.url('comment'), {'text': text})
        self.assertEqual(Comment.objects.count(), 2)
        self.assertContains(self.client.get('/order/comment'), 'نظر دوم')
        self.assertContains(self.client.get(f'/store/product/{self.product.pk}/'), 'نظر اول')

    def test_private_lists(self):
        for action in ['like', 'cart', 'comment']:
            self.client.post(self.url(action), {'text': 'hello'})
        self.client.force_login(User.objects.create_user('other'))
        for action in ['like', 'cart', 'comment']:
            self.assertNotContains(self.client.get('/order/' + action), 'Demo')

    def test_post_and_login_required(self):
        for action in ['like', 'cart', 'comment']:
            self.assertEqual(self.client.get(self.url(action)).status_code, 405)
        self.client.logout()
        for action in ['like', 'cart', 'comment']:
            self.assertEqual(self.client.post(self.url(action)).status_code, 302)
