from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAdminUser

from .models import Ticket
from .serializers import TicketSerializer, TicketCreateSerializer, TicketPurchaseSerializer


class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]

    def get_serializer_class(self):
        if self.action == 'create':
            return TicketCreateSerializer
        elif self.action == 'purchase':
            return TicketPurchaseSerializer
        return TicketSerializer

    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [AllowAny]
        return [permission() for permission in permission_classes]

    @action(detail=False, methods=['get'])
    def available(self, request):
        available_tickets = Ticket.objects.filter(status='available', is_active=True)
        event_id = request.query_params.get('event_id')
        if event_id:
            available_tickets = available_tickets.filter(event_id=event_id)
        serializer = self.get_serializer(available_tickets, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def purchase(self, request):
        serializer = TicketPurchaseSerializer(data=request.data)
        if serializer.is_valid():
            event_id = serializer.validated_data['event_id']
            quantity = serializer.validated_data['quantity']

            tickets = Ticket.objects.filter(
                event_id=event_id,
                status='available',
                is_active=True
            )[:quantity]

            if tickets.count() < quantity:
                return Response(
                    {'error': 'Yetarlicha chipta mavjud emas'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            for ticket in tickets:
                ticket.buyer = request.user
                ticket.status = 'sold'
                ticket.save()

            return Response({
                'message': f'{quantity} ta chipta sotib olindi',
                'tickets': TicketSerializer(tickets, many=True).data
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def my_tickets(self, request):
        tickets = Ticket.objects.filter(buyer=request.user, is_active=True)
        serializer = self.get_serializer(tickets, many=True)
        return Response(serializer.data)