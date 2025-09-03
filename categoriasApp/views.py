from django.shortcuts import render

# Create your views here.

def miTienda(request):
    return render(request, 'categoriasApp/tienda.html')

def electronica(request):
    data = {
        'seccion':'Electrónica 🔌'
    }
    return render(request, 'categoriasApp/productos.html', data)

def jugueteria(request):
    data = {
        'seccion':'Jugueteria 🔫'
    }
    return render(request, 'categoriasApp/productos.html', data)

def ropa(request):
    data = {
        'seccion':'Ropa 👔'
    }
    return render(request, 'categoriasApp/productos.html', data)