from rest_framework import serializers
from event.models import Event, Category, EventReview
from user.serializers import UserProfileSerializer


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'icon', 'created_at']


class EventReviewSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer(read_only=True)

    class Meta:
        model = EventReview
        fields = ['id', 'user', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'created_at', 'user']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class EventListSerializer(serializers.ModelSerializer):
    organizer = UserProfileSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    available_tickets = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = ['id', 'title', 'image', 'category', 'start_date', 'end_date',
                  'location', 'price', 'organizer', 'status', 'available_tickets']

    def get_available_tickets(self, obj):
        return obj.available_tickets()


class EventDetailSerializer(serializers.ModelSerializer):
    organizer = UserProfileSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    reviews = EventReviewSerializer(many=True, read_only=True)
    available_tickets = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'category', 'organizer', 'start_date',
                  'end_date', 'location', 'capacity', 'image',
                  'price', 'status', 'is_featured', 'available_tickets', 'average_rating',
                  'reviews', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_available_tickets(self, obj):
        return obj.available_tickets()

    def get_average_rating(self, obj):
        reviews = obj.reviews.all()
        if reviews.exists():
            return sum(r.rating for r in reviews) / reviews.count()
        return 0


class EventCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = ['title', 'description', 'category', 'start_date', 'end_date',
                  'location', 'capacity', 'image', 'price', 'status']

    def create(self, validated_data):
        validated_data['organizer'] = self.context['request'].user
        return super().create(validated_data)

