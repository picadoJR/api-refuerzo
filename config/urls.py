#importaciones
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from compras.views import ProveedorViewSet, ProductoViewSet, OrdenCompraViewSet

#  IMPORTACIONES SWAGGER
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Configura la documentación automática de la API (Swagger/OpenAPI),
#  definiendo su información básica y permitiendo acceso público.
schema_view = get_schema_view(
    openapi.Info(
        title="API Gestión de Compras",
        default_version='v1',
        description="Documentación de la API del sistema de gestión de compras",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


# Configura las rutas automáticas de la API, registrando los endpoints para proveedores,
#  productos y órdenes de compra.
router = DefaultRouter()
router.register(r'proveedores', ProveedorViewSet)
router.register(r'productos', ProductoViewSet)
router.register(r'ordenes', OrdenCompraViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),

    #  RUTAS SWAGGER
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]