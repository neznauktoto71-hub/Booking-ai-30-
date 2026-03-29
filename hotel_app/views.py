from .serializers import (UserProfileSerializers, CountryListSerializers, CountryDetailSerializers, CityListSerializers,
                          ImageHotelSerializers, ReviewSerializers, BookingHotelSerializers, RoomSerializers,
                          ServiceSerializers, ImageRoomSerializers, CityDetailSerializers, HotelListSerializers,
                          HotelDetailSerializers)

from .models import (UserProfile, Country, City, Hotel, Service,
                     Room, ImageRoom, ImageHotel, Review, BookingHotel)
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .pagination import HotelPagination, RoomPagination
from .filters import HotelFilter, RoomFilter
from .permissions import CheckOwner, CheckRole

from rest_framework import viewsets, generics, permissions

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CountryListViewSet(generics.ListCreateAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['country_name']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CountryDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CityListViewSet(generics.ListCreateAPIView):
    queryset = City.objects.all()
    serializer_class = CityListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['city_name']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CityDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = City.objects.all()
    serializer_class = CityDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class HotelListViewSet(generics.ListCreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['hotel_name']
    pagination_class = HotelPagination
    filterset_class = HotelFilter
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckRole]


class HotelDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckOwner]

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['room_name']
    ordering_fields = ['price']
    filterset_class = RoomFilter
    pagination_class = RoomPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ImageRoomViewSet(viewsets.ModelViewSet):
    queryset = ImageRoom.objects.all()
    serializer_class = ImageRoomSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ImageHotelViewSet(viewsets.ModelViewSet):
    queryset = ImageHotel.objects.all()
    serializer_class = ImageHotelSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class BookingHotelViewSet(viewsets.ModelViewSet):
    queryset = BookingHotel.objects.all()
    serializer_class = BookingHotelSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

