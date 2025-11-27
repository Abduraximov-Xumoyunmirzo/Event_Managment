from rest_framework import serializers
from ticket.models import Ticket
from event.serializers import EventListSerializer
from user.serializers import UserProfileSerializer
from django.utils import timezone



class TicketSerializer(serializers.ModelSerializer):
    event = EventListSerializer(read_only=True)
    buyer = UserProfileSerializer(read_only=True)

    class Meta:
        model = Ticket
        fields = ['id', 'ticket_number', 'event', 'ticket_type', 'price', 'status',
                  'buyer', 'qr_code', 'is_active', 'created_at']
        read_only_fields = ['id', 'ticket_number', 'qr_code', 'created_at', 'buyer']


class TicketCreateSerializer(serializers.ModelSerializer):
    event_id = serializers.IntegerField()
    quantity = serializers.IntegerField(write_only=True, default=1)

    class Meta:
        model = Ticket
        fields = ['event_id', 'ticket_type', 'price', 'quantity']

    def create(self, validated_data):
        quantity = validated_data.pop('quantity', 1)
        event_id = validated_data.pop('event_id')
        tickets = []
        for i in range(quantity):
            ticket = Ticket.objects.create(
                event_id=event_id,
                ticket_number=f"TKT-{event_id}-{timezone.now().timestamp()}-{i}",
                **validated_data
            )
            tickets.append(ticket)
        return tickets[0] if tickets else None


class TicketPurchaseSerializer(serializers.Serializer):
    event_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1, max_value=10)