from django.shortcuts import get_object_or_404, render
from tienda.models import Producto, Categoria

# Create your views here.

def index(request):
    producto_list = Producto.objects.order_by('nombre')[:6]
    categoria_list = Categoria.objects.all()
    context = {
        'producto_list': producto_list,
        'categoria_list': categoria_list
    }
    return render(request,'index.html', context)

def producto (request, producto_id):
    producto = get_object_or_404(Producto, pk=producto_id)
    categoria_list = Categoria.objects.all()
    context = {
        'producto': producto,
        'categoria_list': categoria_list
    }
    return render(request,'producto.html', context)

def categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, pk=categoria_id)
    producto_list = Producto.objects.filter(categoria=categoria)
    categoria_list = Categoria.objects.all()
    context = {
        'categoria': categoria,
        'producto_list': producto_list,
        'categoria_list': categoria_list
    }
    return render(request, 'categoria.html', context)
