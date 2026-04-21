from rest_framework import serializers
from apps.orders.models import Order

class OrderSerializer(serializers.ModelSerializer):
    title = serializers.CharField(max_length=255, help_text='Название заказа')
    description = serializers.CharField(help_text='Описание заказа')
    price = serializers.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        help_text='Цена заказа'
        )
    
    class Meta:
        model = Order
        fields = ['id', 'title', 'description', 'price']