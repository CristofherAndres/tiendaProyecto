from django.shortcuts import render

# Create your views here.

def miTienda(request):
    return render(request, 'categoriasApp/tienda.html')

def electronica(request):
    data = {
        'seccion':'Electrónica 🔌',
        'productos' : [
            {
                'id' : 1,
                'nombre' : 'Celular',
                'descripcion' : 'Puede realizar llamadas',
                'precio' : '$800',
                'image' : 'https://placehold.jp/FF0000/ffffff/150x150.png'
            },
            {
                'id' : 2,
                'nombre' : 'Computador',
                'descripcion' : 'Puede ver peliculas',
                'precio' : '$1500',
                'image' : 'https://placehold.jp/00FF00/ffffff/150x150.png'
            }, 
        ]
    }
    return render(request, 'categoriasApp/productos.html', data)

def jugueteria(request):
    data = {
        'seccion':'Jugueteria 🔫',
                'productos' : [
            {
                'id' : 1,
                'nombre' : 'Autito',
                'descripcion' : 'Es a control remoto',
                'precio' : '$100',
                'image' : 'https://placehold.jp/0000FF/ffffff/150x150.png'
            },
                        {
                'id' : 1,
                'nombre' : 'Autito',
                'descripcion' : 'Es a control remoto',
                'precio' : '$100',
                'image' : 'https://placehold.jp/0000FF/ffffff/150x150.png'
            },
                        {
                'id' : 1,
                'nombre' : 'Autito',
                'descripcion' : 'Es a control remoto',
                'precio' : '$100',
                'image' : 'https://placehold.jp/0000FF/ffffff/150x150.png'
            },
                        {
                'id' : 1,
                'nombre' : 'Autito',
                'descripcion' : 'Es a control remoto',
                'precio' : '$100',
                'image' : 'https://placehold.jp/0000FF/ffffff/150x150.png'
            },
                        {
                'id' : 1,
                'nombre' : 'Autito',
                'descripcion' : 'Es a control remoto',
                'precio' : '$100',
                'image' : 'https://placehold.jp/0000FF/ffffff/150x150.png'
            },
                        {
                'id' : 1,
                'nombre' : 'Autito',
                'descripcion' : 'Es a control remoto',
                'precio' : '$100',
                'image' : 'https://placehold.jp/0000FF/ffffff/150x150.png'
            },
        ]
    }
    return render(request, 'categoriasApp/productos.html', data)

def ropa(request):
    data = {
        'seccion':'Ropa 👔'
    }
    return render(request, 'categoriasApp/productos.html', data)