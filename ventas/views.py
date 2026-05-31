from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Venta

@login_required
def lista_ventas(request):
    q = request.GET.get('q', '').strip()
    fecha_inicio = request.GET.get('fecha_inicio', '')
    fecha_fin = request.GET.get('fecha_fin', '')
    ventas = Venta.objects.select_related('cliente', 'sucursal', 'vendedor', 'metodo_pago').all().order_by('-fecha')
    if q:
        ventas = ventas.filter(folio__icontains=q) | ventas.filter(cliente__nombre__icontains=q)
        ventas = ventas.distinct()
    if fecha_inicio:
        ventas = ventas.filter(fecha__gte=fecha_inicio)
    if fecha_fin:
        ventas = ventas.filter(fecha__lte=fecha_fin)
    paginator = Paginator(ventas, 100)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'ventas/lista_ventas.html', {
        'page_obj': page_obj,
        'q': q,
        'fecha_inicio': fecha_inicio,
        'fecha_fin': fecha_fin,
    })
