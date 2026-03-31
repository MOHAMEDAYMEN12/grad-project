from django.contrib import admin
from .models import Product, UserSearch
from django.db.models import Count

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'market', 'category')
    list_filter = ('market', 'category')
    search_fields = ('name',)

@admin.register(UserSearch)
class UserSearchAdmin(admin.ModelAdmin):
    list_display = ('query', 'user', 'timestamp')
    list_filter = ('timestamp', 'user')
    search_fields = ('query',)
    ordering = ('-timestamp',)
