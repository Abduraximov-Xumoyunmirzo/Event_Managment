from rest_framework import serializers
from django.contrib.auth import get_user_model
import random
import string

User = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['email', 'username', 'first_name', 'last_name', 'phone_number', 'password', 'password_confirm']

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({'password': 'Parollar mos kelmadi'})
        return data

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        return user


class UserPhoneVerificationSerializer(serializers.Serializer):
    phone_number = serializers.CharField()

    def validate_phone_number(self, value):
        if not value.startswith('+998') or len(value) != 13:
            raise serializers.ValidationError('Telefon raqami +998XXXXXXXXX formatida bo\'lishi kerak')
        return value

    def create(self, validated_data):
        phone_number = validated_data['phone_number']
        sms_code = ''.join(random.choices(string.digits, k=6))
        User.objects.filter(phone_number=phone_number).update(sms_verification_code=sms_code)

        return {'message': 'SMS kod yuborildi', 'sms_code': sms_code}


class UserSMSVerifySerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    sms_code = serializers.CharField()

    def validate(self, data):
        try:
            user = User.objects.get(phone_number=data['phone_number'])
            if user.sms_verification_code != data['sms_code']:
                raise serializers.ValidationError('SMS kod noto\'g\'ri')
            return data
        except User.DoesNotExist:
            raise serializers.ValidationError('Foydalanuvchi topilmadi')


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'first_name', 'last_name', 'phone_number',
                  'profile_image', 'bio', 'is_phone_verified', 'created_at']
        read_only_fields = ['id', 'created_at', 'is_phone_verified']


class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'profile_image', 'bio']
