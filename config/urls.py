from django.contrib import admin
from django.urls import path, include
from django.apps import apps
from rest_framework import viewsets, routers, permissions

from api.serializers import build_serializer

router = routers.DefaultRouter()

for model in apps.get_app_config("api").get_models():
    nombre = model._meta.model_name  # ej. carventa
    vista = type(
        f"{model.__name__}ViewSet",
        (viewsets.ModelViewSet,),  # antes: ReadOnlyModelViewSet (solo lectura)
        {
            "queryset": model.objects.all().order_by("pk"),
            "serializer_class": build_serializer(model),
            # Solo para práctica local: permite GET, POST, PATCH y DELETE sin login.
            "permission_classes": [permissions.AllowAny],
        },
    )
    router.register(nombre, vista, basename=nombre)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
]