from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    def __str__(self):
        return self.nombre

class Sucursal(models.Model):
    nombre = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=100, blank=True, null=True)
    estado = models.CharField(max_length=100, blank=True, null=True)
    pais = models.CharField(max_length=100, blank=True, null=True)
    latitud = models.DecimalField(max_digits=10, decimal_places=6, blank=True, null=True)
    longitud = models.DecimalField(max_digits=10, decimal_places=6, blank=True, null=True)
    imagen = models.ImageField(upload_to='sucursales/', blank=True, null=True)
    def __str__(self):
        return f'{self.nombre} - {self.ciudad}'

class MetodoPago(models.Model):
    nombre = models.CharField(max_length=100)
    def __str__(self):
        return self.nombre

class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    def __str__(self):
        return self.nombre

class Vendedor(models.Model):
    nombre = models.CharField(max_length=150)
    sucursal = models.ForeignKey(Sucursal, on_delete=models.CASCADE)
    imagen = models.ImageField(upload_to='vendedores/', blank=True, null=True)
    def __str__(self):
        return self.nombre

class Producto(models.Model):
    ACTIVO = 'activo'
    INACTIVO = 'inactivo'
    STATUS_CHOICES = [(ACTIVO, 'Activo'), (INACTIVO, 'Inactivo')]

    codigo = models.CharField(max_length=50)
    nombre = models.CharField(max_length=150)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    precio = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=ACTIVO)
    def __str__(self):
        return f'{self.codigo} - {self.nombre}'
