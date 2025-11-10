from rest_framework import viewsets
from rest_framework import serializers
from .models import Producto

# ---- Serializador ----
class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = '__all__'

# ---- Vista tipo API ----
class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
