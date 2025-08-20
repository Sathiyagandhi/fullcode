from rest_framework import serializers
from . models import register,Blood_donor

class registerserializers(serializers.ModelSerializer):
    class Meta:
        model=register
        fields='__all__'

class blood_donorserializers(serializers.ModelSerializer):
    class Meta:
        model=Blood_donor
        fields='__all__'

