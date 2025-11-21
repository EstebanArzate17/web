from django.shortcuts import render
from .models import proveedor, producto

def registroProveedor(request):
    mensaje = ""

    if request.method == "POST":
        nombre = request.POST.get("nombreProveedor")
        telefono = request.POST.get("telefono")
        correo = request.POST.get("correo")

        nuevo = proveedor(
            nombreProveedor=nombre,
            telefono=telefono,
            correo=correo
        )
        nuevo.save()

        mensaje = "Proveedor registrado correctamente"

    proveedores = proveedor.objects.all()

    return render(request, "registro_proveedores.html", {
        'mensaje': mensaje,
        'proveedores': proveedores
    })


def registroProducto(request):
    mensaje = ""

    if request.method == "POST":
        nombre = request.POST.get("nombre")
        compra = request.POST.get("preciocompra")
        venta = request.POST.get("precioventa")
        idprov = request.POST.get("idProveedor_id")

        nuevo = producto(
            nombre=nombre,
            preciocompra=compra,
            precioventa=venta,
            idProveedor_id=idprov
        )
        nuevo.save()

        mensaje = "Producto registrado correctamente"

    productos = producto.objects.all()

    return render(request, "registro_productos.html", {
        'mensaje': mensaje,
        'productos': productos
    })
