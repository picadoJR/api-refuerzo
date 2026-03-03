#importaciones
from rest_framework import viewsets
from .models import Proveedor, Producto, OrdenCompra
from .serializers import ProveedorSerializer, ProductoSerializer, OrdenCompraSerializer

# ViewSet que crea automáticamente un CRUD (listar, crear, actualizar y eliminar)
#  para el modelo Proveedor usando su serializer.
class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer
class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer


# ViewSet que genera automáticamente un CRUD (listar, crear, actualizar y eliminar) 
# para el modelo Producto usando su serializer.

class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

# ViewSet que genera automáticamente un CRUD (listar, crear, actualizar y eliminar) 
# para el modelo ordenCompra usando su serializer.

class OrdenCompraViewSet(viewsets.ModelViewSet):
    queryset = OrdenCompra.objects.all()
    serializer_class = OrdenCompraSerializer

    