from django.contrib import admin

# Register your models here.

from .models import Categoria, Producto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'pub_date')
    list_filter = ('pub_date',)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'pub_date')
    list_filter = ('categoria', 'pub_date')
    search_fields = ('nombre', 'categoria__nombre')