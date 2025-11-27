from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import Booking
from .serializers import (
    BookingListSerializer, BookingDetailSerializer,
    BookingCreateSerializer, BookingConfirmSerializer, BookingCancelSerializer
)


class BookingViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['event', 'status', 'payment_verified']

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return BookingDetailSerializer
        elif self.action == 'create':
            return BookingCreateSerializer
        elif self.action == 'confirm':
            return BookingConfirmSerializer
        elif self.action == 'cancel':
            return BookingCancelSerializer
        return BookingListSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):
        booking = self.get_object()
        serializer = BookingConfirmSerializer(data=request.data)

        if serializer.is_valid():
            booking.transaction_id = serializer.validated_data['transaction_id']
            booking.payment_verified = serializer.validated_data['payment_verified']
            booking.status = 'confirmed'
            booking.confirmation_date = timezone.now()
            booking.save()

            return Response({
                'message': 'Bron tasdiqlandi',
                'booking': BookingDetailSerializer(booking).data
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        booking = self.get_object()

        if booking.status == 'completed':
            return Response(
                {'error': 'Tugatilgan bronni bekor qilib bo\'lmaydi'},
                status=status.HTTP_400_BAD_REQUEST
            )

        booking.status = 'cancelled'
        booking.cancelled_date = timezone.now()
        booking.save()

        return Response({
            'message': 'Bron bekor qilingan',
            'booking': BookingDetailSerializer(booking).data
        }, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'])
    def my_bookings(self, request):
        bookings = self.get_queryset()
        serializer = self.get_serializer(bookings, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        now = timezone.now()
        bookings = self.get_queryset().filter(
            event__start_date__gte=now,
            status__in=['pending', 'confirmed']
        )
        serializer = self.get_serializer(bookings, many=True)
        return Response(serializer.data)
