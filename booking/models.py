from django.db import models
from user.models import User
from event.models import Event


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Tasdiqlanmagan'),
        ('confirmed', 'Tasdiqlangan'),
        ('completed', 'Tugatilgan'),
        ('cancelled', 'Bekor qilingan'),
    ]

    PAYMENT_METHOD_CHOICES = [
        ('card', 'Plastik karta'),
        ('bank_transfer', 'Bank o\'tkazmasi'),
        ('cash', 'Naqd pul'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        blank=True
    )
    payment_verified = models.BooleanField(default=False)
    transaction_id = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    booking_date = models.DateTimeField(auto_now_add=True)
    confirmation_date = models.DateTimeField(null=True, blank=True)
    cancelled_date = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = 'Bron qilish'
        verbose_name_plural = 'Bronlar'
        ordering = ['-booking_date']
        unique_together = ['user', 'event']

    def __str__(self):
        return f'{self.user.username} - {self.event.title}'

    def calculate_total_price(self):
        return self.event.price * self.quantity