from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Categoria, Cliente, Producto, Sucursal, Vendedor, MetodoPago

@login_required
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'catalogos/lista_categorias.html', {'categorias': categorias})

@login_required
def lista_clientes(request):
    q = request.GET.get('q', '').strip()
    clientes = Cliente.objects.all()
    if q:
        clientes = clientes.filter(nombre__icontains=q)
    return render(request, 'catalogos/lista_clientes.html', {'clientes': clientes, 'q': q})

@login_required
def lista_productos(request):
    q = request.GET.get('q', '').strip()
    status_f = request.GET.get('status', '')
    productos = Producto.objects.select_related('categoria').all()
    if q:
        productos = productos.filter(nombre__icontains=q)
    if status_f:
        productos = productos.filter(status=status_f)
    return render(request, 'catalogos/lista_productos.html', {'productos': productos, 'q': q, 'status_f': status_f})

@login_required
def lista_sucursales(request):
    sucursales = Sucursal.objects.all()
    return render(request, 'catalogos/lista_sucursales.html', {'sucursales': sucursales})

@login_required
def lista_vendedores(request):
    vendedores = Vendedor.objects.select_related('sucursal').all()
    return render(request, 'catalogos/lista_vendedores.html', {'vendedores': vendedores})

@login_required
def lista_metodos_pago(request):
    metodos = MetodoPago.objects.all()
    return render(request, 'catalogos/lista_metodos_pago.html', {'metodos': metodos})
