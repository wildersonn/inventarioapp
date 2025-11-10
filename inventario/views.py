from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from .models import Producto


# 📌 Página principal: lista de productos
def inicio(request):
    productos = Producto.objects.all()
    return render(request, 'inventario/lista_productos.html', {'productos': productos})


# 📌 Agregar producto
def agregar_producto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        try:
            cantidad = int(request.POST.get('cantidad', 0))
        except ValueError:
            cantidad = 0
        try:
            precio = Decimal(request.POST.get('precio', '0').replace(',', '.'))
        except Exception:
            precio = Decimal('0.00')

        Producto.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            cantidad=cantidad,
            precio=precio
        )
        return redirect('inicio')  # vuelve al listado

    return render(request, 'inventario/agregar_producto.html')  # usa el HTML correcto


# 📌 Editar producto
def editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)

    if request.method == 'POST':
        producto.nombre = request.POST.get('nombre', producto.nombre).strip()
        producto.descripcion = request.POST.get('descripcion', producto.descripcion).strip()
        try:
            producto.cantidad = int(request.POST.get('cantidad', producto.cantidad))
        except ValueError:
            pass
        try:
            producto.precio = Decimal(request.POST.get('precio', str(producto.precio)).replace(',', '.'))
        except Exception:
            pass
        producto.save()
        return redirect('inicio')

    return render(request, 'inventario/editar_producto.html', {'producto': producto})


# 📌 Eliminar producto
def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    producto.delete()
    return redirect('inicio')
