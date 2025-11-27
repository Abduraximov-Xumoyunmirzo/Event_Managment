from django.contrib import admin
from .models import Event, Category, EventReview


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']
    list_filter = ['created_at']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'organizer', 'category', 'start_date', 'status',
                    'capacity', 'price', 'is_featured']
    list_filter = ['status', 'category', 'is_featured', 'start_date']
    search_fields = ['title', 'organizer__email', 'location']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Asosiy ma\'lumot', {
            'fields': ('title', 'description', 'category', 'organizer', 'image')
        }),
        ('Vaqt va joylanish', {
            'fields': ('start_date', 'end_date', 'location', 'latitude', 'longitude')
        }),
        ('Chiptalar va narx', {
            'fields': ('capacity', 'price')
        }),
        ('Status', {
            'fields': ('status', 'is_featured')
        }),
        ('Vaqtlar', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    actions = ['make_published', 'make_cancelled']

    def make_published(self, request, queryset):
        updated = queryset.update(status='published')
        self.message_user(request, f'{updated} ta tadbir nashr qilingan')

    make_published.short_description = "Nashr qilish"

    def make_cancelled(self, request, queryset):
        updated = queryset.update(status='cancelled')
        self.message_user(request, f'{updated} ta tadbir bekor qilingan')

    make_cancelled.short_description = "Bekor qilish"


@admin.register(EventReview)
class EventReviewAdmin(admin.ModelAdmin):
    list_display = ['event', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['event__title', 'user__email']
    readonly_fields = ['created_at', 'user', 'event']
