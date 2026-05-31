from rest_framework import serializers

from .models import precos

class PrecosSerializer(serializers.ModelSerializer):
    class Meta:
        model = precos
        fields = '__all__'