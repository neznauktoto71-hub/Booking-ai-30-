from rest_framework import serializers

from .models import (UserProfile, Country, City, Hotel, Service,
                     Room, ImageRoom, ImageHotel, Review, BookingHotel)


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class CountryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name', 'country_image']

class CityListSerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image']

class ServiceSerializers(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'service_name', 'service_image']

class HotelListSerializers(serializers.ModelSerializer):
    country = CountryListSerializers(read_only=True)
    city = CityListSerializers(read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_reviews = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id', 'country', 'city', 'hotel_name', 'hotel_image', 'get_avg_rating', 'get_count_reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_reviews(self, obj):
        return obj.get_avg_rating()

class HotelSimpleSerializers(serializers.ModelSerializer):
    country = CountryListSerializers(read_only=True)
    city = CityListSerializers(read_only=True)
    owner = UserProfileSerializers()
    service = ServiceSerializers(read_only=True, many=True)
    class Meta:
        model = Hotel
        fields = ['country', 'city', 'service', 'hotel_name',
                  'hotel_image', 'description']


class CountryDetailSerializers(serializers.ModelSerializer):
    hotel_country = HotelListSerializers(read_only=True, many=True)
    class Meta:
        model = Country
        fields = ['id', 'country_name', 'country_name', 'hotel_country']

class CityDetailSerializers(serializers.ModelSerializer):
    city_hotel = HotelListSerializers(read_only=True, many=True)
    class Meta:
        model = City
        fields = ['id', 'city_name']

class RoomSerializers(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'

class ImageRoomSerializers(serializers.ModelSerializer):
    class Meta:
        model = ImageRoom
        fields = '__all__'

class ImageHotelSerializers(serializers.ModelSerializer):
    class Meta:
        model = ImageHotel
        fields = '__all__'

class ReviewSerializers(serializers.ModelSerializer):
    user = UserProfileSerializers()

    class Meta:
        model = Review
        fields = ['id', 'user', 'comment', 'stars']

class BookingHotelSerializers(serializers.ModelSerializer):
    class Meta:
        model = BookingHotel
        fields = '__all__'

class HotelDetailSerializers(serializers.ModelSerializer):
    country = CountryListSerializers(read_only=True)
    city = CityListSerializers(read_only=True)
    owner = UserProfileSerializers()
    service = ServiceSerializers(read_only=True, many=True)
    images_hotel = ImageHotelSerializers(read_only=True, many=True)
    reviews = ReviewSerializers(read_only=True, many=True)
    class Meta:
        model = Hotel
        fields = ['id', 'country', 'city', 'service', 'hotel_name',
                  'hotel_image', 'description', 'owner', 'images_hotel', 'reviews']
