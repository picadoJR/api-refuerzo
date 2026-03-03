 # Importa el módulo models para crear modelos de base de datos

from django.db import models



# Modelo que almacena los datos básicos del proveedor
#  y controla si está activo en el sistema.
class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    nit = models.CharField(max_length=20, unique=True)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()
    direccion = models.CharField(max_length=200)
    activo = models.BooleanField(default=True)

# muestra el nombre del proveedor  
    def __str__(self):
        return self.nombre


#  Modelo que almacena la información del producto,
#  incluyendo precio, stock y su relación con un proveedor.
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE)


# muestra el nombre del producto.
    def __str__(self):
        return self.nombre


#  Modelo que registra una orden de compra con fecha automática,
#  proveedor asociado, total y estado.
class OrdenCompra(models.Model):
    fecha = models.DateField(auto_now_add=True)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=50)


# Sirve para mostrar la orden con su ID y el nombre del proveedor.
    def __str__(self):
        return f"Orden {self.id} - {self.proveedor.nombre}"
