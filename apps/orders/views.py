from drf_spectacular.utils import extend_schema, OpenApiExample
from rest_framework import viewsets

from apps.orders.models import Order
from apps.orders.serializers import OrderSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    @extend_schema(
        tags=["Заказы"],
        summary="Получить список заказов",
        description="Этот эндпоинт позволяет получить список всех заказов.",
        responses={200: OrderSerializer(many=True)},
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @extend_schema(
        tags=["Orders"],
        summary="Создать новый заказ",
        description="Создаёт новый заказ и возвращает его данные.",
        request=OrderSerializer,
        examples=[
            OpenApiExample(
                "Создание заказа",
                value={
                    "title": "Заказ на ноутбук",
                    "description": "Ноутбук Dell XPS 13",
                    "price": 150000
                }
            ),
        ],
        responses={201: OrderSerializer},
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @extend_schema(
        tags=["Orders"],
        summary="Получить детали заказа",
        description="Возвращает детали заказа с указанным ID.",
        responses=OrderSerializer,
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @extend_schema(
        tags=["Orders"],
        summary="Удалить заказ",
        description="Удаляет заказ с указанным ID.",
        request=OrderSerializer,
        examples=[
            OpenApiExample(
                "Удаление заказа",
                value={
                    "id": 1
                }
            ),
        ],
        responses={204: None},
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
    
    @extend_schema(
        tags=["Orders"],
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)


    @extend_schema(
        tags=["Orders"],        
          summary="Обновить заказ",
            description="Обновляет заказ с указанным ID.",
            request=OrderSerializer,
            examples=[
                OpenApiExample(
                    "Обновление заказа",
                    value={
                        "id": 1
                    }
                ),
            ],
            responses={204: None},
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)