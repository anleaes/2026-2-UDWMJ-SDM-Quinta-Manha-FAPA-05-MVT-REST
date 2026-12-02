from rest_framework import serializers
from protections.models import Protection

class ProtectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Protection
        fields = "__all__"