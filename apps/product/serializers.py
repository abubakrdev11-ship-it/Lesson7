from rest_framework import serializers
from apps.product.models import Product

class ProductSerializer(serializers.ModelSerializer):
    name = serializers.CharField(max_length=255, help_text='Название продукта')
    description = serializers.CharField(help_text='Описание продукта')
    price = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text='Цена продукта'
        )

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price']