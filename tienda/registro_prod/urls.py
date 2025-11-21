from django.urls import path
from registro_prod.views import registroProveedor, registroProducto

urlpatterns = [
    path('proveedores/', registroProveedor, name='registro_proveedores'),
    path('productos/', registroProducto, name='registro_productos'),
]
