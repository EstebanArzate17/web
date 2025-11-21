from django.db import models

# Create your models here.


class proveedor(models.Model):
    idProveedor=models.IntegerField(primary_key=True)
    nombreProveedor=models.CharField(max_length=50)
    telefono=models.CharField(max_length=10)
    correo=models.EmailField()

class producto(models.Model):
    idProducto = models.AutoField(primary_key=True)
    nombre=models.CharField(max_length=50)
    preciocompra=models.FloatField()
    precioventa=models.FloatField()
 
    idProveedor=models.ForeignKey(proveedor, to_field='idProveedor', on_delete=models.CASCADE, related_name='Productos',default=1)

class trabajador(models.Model):
    id_trabajador=models.IntegerField(primary_key=True)
    nombre=models.CharField(max_length=50)
    telefono=models.CharField(max_length=10)

class venta(models.Model):
    idVenta=models.AutoField(primary_key=True)
    fechaVenta=models.DateTimeField(auto_now_add=True)
    cantidad=models.IntegerField()
    total=models.FloatField()

    idProducto = models.ForeignKey(producto, to_field='idProducto', on_delete=models.CASCADE, related_name='ventas')
    idTrabajador = models.ForeignKey(trabajador, to_field='id_trabajador', on_delete=models.CASCADE, related_name='ventas_realizadas')
    
    
