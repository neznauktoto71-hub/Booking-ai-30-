from .views import (UserProfileViewSet, CityListViewSet, CityDetailViewSet, HotelListViewSet, HotelDetailViewSet,
                    RoomViewSet, ServiceViewSet, ImageRoomViewSet, ImageHotelViewSet,
                    ReviewViewSet, BookingHotelViewSet, CountryListViewSet, CountryDetailViewSet)
from rest_framework import routers
from django.urls import path, include

router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename='user-profile')
router.register(r'room', RoomViewSet, basename='room')
router.register(r'service', ServiceViewSet, basename='service')
router.register(r'image_room', ImageRoomViewSet, basename='image-room')
router.register(r'image_hotel', ImageHotelViewSet, basename='image-hotel')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'booking_hotel', BookingHotelViewSet, basename='booking-hotel')


urlpatterns = [
    path('', include(router.urls)),

    path('city/', CityListViewSet.as_view(), name='city-list'),
    path('city/<int:pk>/', CityDetailViewSet.as_view(), name='city-detail'),
    path('country/', CountryListViewSet.as_view(), name='country-list'),
    path('country/<int:pk>/', CountryDetailViewSet.as_view(), name='country-detail'),
    path('hotel/', HotelListViewSet.as_view(), name='hotel-list'),
    path('hotel/<int:pk>/', HotelDetailViewSet.as_view(), name='hotel-detail')
]
