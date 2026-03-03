#importacion
from rest_framework import serializers
from .models import Proveedor, Producto, OrdenCompra



# Serializador que convierte el modelo Proveedor en JSON y viceversa, 
# incluyendo todos sus campos.
class ProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proveedor
        fields = '__all__'

    #  REGLA 1: No permitir precio negativo
    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "El precio debe ser mayor que 0."
            )
        return value
class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = '__all__'


# Serializador que convierte el modelo OrdenCompra en JSON y viceversa,
#  incluyendo todos sus campos.

class OrdenCompraSerializer(serializers.ModelSerializer):

    class Meta:
        model = OrdenCompra
        fields = '__all__'

    #  REGLA 2: No permitir crear orden si proveedor está inactivo
    def validate(self, data):
        proveedor = data.get("proveedor")

        if proveedor and not proveedor.activo:
            raise serializers.ValidationError(
                "No se puede crear una orden con un proveedor inactivo."
            )

        return data

    #  REGLA 3: Calcular total automáticamente
    def create(self, validated_data):
        orden = OrdenCompra.objects.create(**validated_data)

        # Calcula el total automáticamente
        orden.total = orden.cantidad * orden.producto.precio
        orden.save()

        return orden
