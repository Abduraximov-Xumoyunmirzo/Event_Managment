from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'event', 'quantity', 'total_price', 'status',
                    'payment_verified', 'booking_date']
    list_filter = ['status', 'payment_verified', 'booking_date', 'payment_method']
    search_fields = ['user__email', 'event__title', 'transaction_id']
    readonly_fields = ['booking_date', 'confirmation_date', 'cancelled_date', 'user']

    fieldsets = (
        ('Bron ma\'lumoti', {
            'fields': ('user', 'event', 'quantity')
        }),
        ('Narx', {
            'fields': ('total_price',)
        }),
        ('To\'lov', {
            'fields': ('payment_method', 'payment_verified', 'transaction_id')
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Vaqtlar', {
            'fields': ('booking_date', 'confirmation_date', 'cancelled_date')
        }),
        ('Qo\'shimcha', {
            'fields': ('notes',),
            'classes': ('collapse',)
        }),
    )

    actions = ['confirm_booking', 'cancel_booking']

    def confirm_booking(self, request, queryset):
        from django.utils import timezone
        updated = queryset.update(status='confirmed', confirmation_date=timezone.now())
        self.message_user(request, f'{updated} ta bron tasdiqlandi')

    confirm_booking.short_description = "Tasdiqlash"

    def cancel_booking(self, request, queryset):
        from django.utils import timezone
        updated = queryset.update(status='cancelled', cancelled_date=timezone.now())
        self.message_user(request, f'{updated} ta bron bekor qilingan')

    cancel_booking.short_description = "Bekor qilish"