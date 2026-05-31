from django.core.management.base import BaseCommand
from openpyxl import load_workbook
from datetime import datetime
from decimal import Decimal
from catalogos.models import Categoria, Sucursal, MetodoPago, Cliente, Vendedor, Producto
from ventas.models import Venta, DetalleVenta

class Command(BaseCommand):
    help = 'Importa datos desde el archivo Excel DashBoard2021.xlsx'

    def add_arguments(self, parser):
        parser.add_argument('--archivo', type=str, required=True)

    def handle(self, *args, **options):
        archivo = options['archivo']
        wb = load_workbook(archivo, data_only=True)
        ws = wb['BaseDeDatos']
        filas = list(ws.iter_rows(values_only=True))
        # Detectar si los encabezados están en la fila 0 o en la fila 1
        if isinstance(filas[0][0], str):
            encabezados = filas[0]
            datos = filas[1:]
        else:
            encabezados = filas[1]
            datos = filas[2:]
        ventas_temporales = {}
        for fila in datos:
            registro = dict(zip(encabezados, fila))
            fecha_valor = registro.get('Fecha')
            if not fecha_valor:
                continue
            categoria_nombre = str(registro.get('Categoria') or registro.get('Categor\u00eda') or '').strip()
            ciudad = str(registro.get('Ciudad', '') or '').strip()
            estado = str(registro.get('Provincia', '') or '').strip()
            metodo_pago_nombre = str(registro.get('Forma de pago') or registro.get('froma de pago') or '').strip()
            cliente_nombre = str(registro.get('Cliente', '') or '').strip()
            vendedor_nombre = str(registro.get('Vendedor', '') or '').strip()
            sucursal_nombre = str(registro.get('Empresa', '') or '').strip()
            nombre_producto = str(registro.get('Producto', '') or '').strip()
            folio = str(registro.get('Documento', '') or '').strip()
            if isinstance(fecha_valor, datetime):
                fecha = fecha_valor.date()
            else:
                fecha = datetime.strptime(str(fecha_valor), '%Y-%m-%d').date()
            cantidad = Decimal(str(registro.get('Cantidad') or 0))
            precio_unitario = Decimal(str(registro.get('Precio') or 0))
            importe = Decimal(str(registro.get('Ventas') or 0))
            categoria, _ = Categoria.objects.get_or_create(nombre=categoria_nombre)
            sucursal, _ = Sucursal.objects.get_or_create(nombre=sucursal_nombre, defaults={'ciudad': ciudad, 'estado': estado, 'pais': 'Ecuador'})
            metodo_pago, _ = MetodoPago.objects.get_or_create(nombre=metodo_pago_nombre)
            cliente, _ = Cliente.objects.get_or_create(nombre=cliente_nombre)
            vendedor, _ = Vendedor.objects.get_or_create(nombre=vendedor_nombre, defaults={'sucursal': sucursal})
            producto, _ = Producto.objects.get_or_create(nombre=nombre_producto, defaults={'codigo': nombre_producto[:50], 'categoria': categoria, 'precio': precio_unitario})
            if folio not in ventas_temporales:
                ventas_temporales[folio] = {'fecha': fecha, 'cliente': cliente, 'sucursal': sucursal, 'vendedor': vendedor, 'metodo_pago': metodo_pago, 'subtotal': importe, 'impuesto': Decimal('0'), 'total': importe, 'detalles': []}
            else:
                ventas_temporales[folio]['total'] += importe
                ventas_temporales[folio]['subtotal'] += importe
            ventas_temporales[folio]['detalles'].append({'producto': producto, 'cantidad': cantidad, 'precio_unitario': precio_unitario, 'importe': importe})
        for folio, info in ventas_temporales.items():
            venta, creada = Venta.objects.get_or_create(folio=folio, defaults={'fecha': info['fecha'], 'cliente': info['cliente'], 'sucursal': info['sucursal'], 'vendedor': info['vendedor'], 'metodo_pago': info['metodo_pago'], 'subtotal': info['subtotal'], 'impuesto': info['impuesto'], 'total': info['total']})
            if creada:
                for d in info['detalles']:
                    DetalleVenta.objects.create(venta=venta, producto=d['producto'], cantidad=d['cantidad'], precio_unitario=d['precio_unitario'], importe=d['importe'])
        self.stdout.write(self.style.SUCCESS('Importacion completada correctamente'))
