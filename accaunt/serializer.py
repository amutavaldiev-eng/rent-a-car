from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['id','username','password','password2']
    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError('pass word not match')
        return super().validate(data)
    
    def create(self,data):
        user = User.objects.create_user(username=data['username'],password=data['password'])
        return user
