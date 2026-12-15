from django.contrib import admin
from .models import Like, CartItem, Comment


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'product')


@admin.register(CartItem)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'quantity')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'text', 'created_at')
