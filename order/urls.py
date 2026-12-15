from django.urls import path
from . import views

app_name = 'order'
urlpatterns = [
    path('like', views.likes, name='likes'),
    path('like/<int:pk>', views.like, name='like'),
    path('cart', views.cart, name='cart'),
    path('cart/<int:pk>', views.change_cart, name='change_cart'),
    path('comment', views.comments, name='comments'),
    path('comment/<int:pk>', views.add_comment, name='add_comment'),
]
