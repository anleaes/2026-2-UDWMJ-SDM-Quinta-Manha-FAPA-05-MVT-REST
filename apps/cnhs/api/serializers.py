from rest_framework import serializers
from cnhs.models    import CNH

class CNHSerializer(serializers.ModelSerializer):
    class Meta:
        model  = CNH
        fields = "__all__"