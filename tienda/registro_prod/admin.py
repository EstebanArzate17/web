from django.contrib import admin
from .models import proveedor, producto, trabajador, venta

admin.site.register(proveedor)
admin.site.register(producto)
admin.site.register(trabajador)    
admin.site.register(venta)
