from drf_spectacular.utils import extend_schema, OpenApiExample
from rest_framework import viewsets

from apps.product.models import Product
from apps.product.serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    @extend_schema(
        tags=["Продукты"],
        summary="Получить список продуктов",
        description="Этот эндпоинт позволяет получить список всех продуктов.",
        responses={200: ProductSerializer(many=True)},
    )
    def list(seldf, request, *args, **kwargs):
        return super().list(request, *args, **kwargs
    )

    @extend_schema(
        tags=["Products"],
        summary="Создать товар",
        description="Создает новый товар и возвращает его данные",
        request=ProductSerializer,
        examples=[
            OpenApiExample(
                "Создание товара",
                value={
                    "name": "Ноутбук",
                    "price": "54999.99",
                    "description": "Ноутбук для учебы и работы",
                },
                request_only=True,
            )
        ],
        responses={201: ProductSerializer, 400: None},
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @extend_schema(
        tags=["Products"],
        summary="Детали товара",
        description="Возвращает информацию о товаре по его ID",
        responses={200: ProductSerializer, 404: None},
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @extend_schema(
        tags=["Products"],
        summary="Обновить товар (полностью)",
        description="Полностью заменяет данные товара по ID",
        request=ProductSerializer,
        responses={200: ProductSerializer, 400: None, 404: None},
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @extend_schema(
        tags=["Products"],
        summary="Обновить товар (частично)",
        description="Частично обновляет данные товара по ID",
        request=ProductSerializer,
        responses={200: ProductSerializer, 400: None, 404: None},
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @extend_schema(
        tags=["Products"],
        summary="Удалить товар",
        description="Удаляет товар по ID",
        responses={204: None, 404: None},
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
    