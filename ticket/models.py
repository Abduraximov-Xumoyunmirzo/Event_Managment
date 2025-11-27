from django.db import models
from user.models import User
from event.models import Event


class Ticket(models.Model):
    TICKET_TYPE_CHOICES = [
        ('vip', 'VIP'),
        ('standard', 'Standart'),
        ('economy', 'Ekonom'),
    ]

    STATUS_CHOICES = [
        ('available', 'Mavjud'),
        ('sold', 'Sotilgan'),
        ('expired', 'Muddati tugagan'),
    ]

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='tickets'
    )
    ticket_type = models.CharField(
        max_length=20,
        choices=TICKET_TYPE_CHOICES,
        default='standard'
    )
    ticket_number = models.CharField(max_length=50, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='available'
    )
    buyer = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='purchased_tickets'
    )
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Chipta'
        verbose_name_plural = 'Chiptalar'
        ordering = ['event', 'ticket_type']

    def __str__(self):
        return f'{self.ticket_number} - {self.event.title}'