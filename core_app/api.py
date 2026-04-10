from rest_framework import serializers, generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Ad, Category, City


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'name']


class AdSerializer(serializers.ModelSerializer):
    author_name = serializers.SerializerMethodField()
    category_name = serializers.CharField(source='category.name', read_only=True)
    city_name = serializers.CharField(source='city.name', read_only=True)

    class Meta:
        model = Ad
        fields = [
            'id', 'uuid', 'title', 'description', 'price',
            'image', 'is_top', 'created_at',
            'author_name', 'category', 'category_name',
            'city', 'city_name',
        ]
        read_only_fields = ['uuid', 'created_at', 'author_name', 'category_name', 'city_name']

    def get_author_name(self, obj):
        return f"{obj.author.first_name} {obj.author.last_name}".strip() or obj.author.username

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        validated_data['is_moderated'] = False
        return super().create(validated_data)


class AdListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = AdSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Ad.objects.filter(is_moderated=True).order_by('-is_top', '-created_at')
