from rest_framework import serializers
from booking.models import Booking
from event.models import Event
from event.serializers import EventListSerializer
from user.serializers import UserProfileSerializer


class BookingListSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer(read_only=True)
    event = EventListSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'user', 'event', 'quantity', 'total_price', 'status',
                  'payment_method', 'payment_verified', 'booking_date']
        read_only_fields = ['id', 'booking_date', 'user']


class BookingDetailSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer(read_only=True)
    event = EventListSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'user', 'event', 'quantity', 'total_price', 'status',
                  'payment_method', 'payment_verified', 'transaction_id', 'notes',
                  'booking_date', 'confirmation_date', 'cancelled_date']
        read_only_fields = ['id', 'booking_date', 'confirmation_date', 'cancelled_date', 'user']


class BookingCreateSerializer(serializers.ModelSerializer):
    event_id = serializers.IntegerField()

    class Meta:
        model = Booking
        fields = ['event_id', 'quantity', 'payment_method', 'notes']

    def validate_quantity(self, value):
        if value < 1 or value > 10:
            raise serializers.ValidationError('Miqdor 1-10 orasida bo\'lishi kerak')
        return value

    def create(self, validated_data):
        event_id = validated_data.pop('event_id')
        event = Event.objects.get(id=event_id)
        quantity = validated_data['quantity']
        total_price = event.price * quantity

        booking = Booking.objects.create(
            user=self.context['request'].user,
            event=event,
            total_price=total_price,
            **validated_data
        )
        return booking


class BookingConfirmSerializer(serializers.Serializer):
    transaction_id = serializers.CharField()
    payment_verified = serializers.BooleanField()


class BookingCancelSerializer(serializers.Serializer):
    reason = serializers.CharField(required=False)