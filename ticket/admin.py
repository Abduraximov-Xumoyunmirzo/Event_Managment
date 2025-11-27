from django.contrib import admin
from .models import Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['ticket_number', 'event', 'ticket_type', 'price', 'status',
                    'buyer', 'is_active']
    list_filter = ['status', 'ticket_type', 'is_active', 'event']
    search_fields = ['ticket_number', 'event__title', 'buyer__email']
    readonly_fields = ['ticket_number', 'created_at', 'updated_at']

    fieldsets = (
        ('Chipta ma\'lumoti', {
            'fields': ('ticket_number', 'event', 'ticket_type', 'price')
        }),
        ('Holati', {
            'fields': ('status', 'is_active')
        }),
        ('Sotuvchi', {
            'fields': ('buyer',)
        }),
        ('QR kod', {
            'fields': ('qr_code',)
        }),
        ('Vaqtlar', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    actions = ['make_sold', 'make_available']

    def make_sold(self, request, queryset):
        updated = queryset.update(status='sold')
        self.message_user(request, f'{updated} ta chipta sotilgan')

    make_sold.short_description = "Sotilgan deb belgilash"

    def make_available(self, request, queryset):
        updated = queryset.update(status='available')
        self.message_user(request, f'{updated} ta chipta mavjud deb belgilash')

    make_available.short_description = "Mavjud deb belgilash"
