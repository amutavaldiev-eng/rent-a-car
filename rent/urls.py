from django.urls import path,include
from .views import *
urlpatterns = [
    path('categories/',CategoryListCreate.as_view(),name='category-list-create'),
    path('categories/<int:pk>/',CategoryUpdateDelete.as_view(),name='category-detail'),
    path('cars/',CarListCreate.as_view(),name='car-list-create'),
    path('cars/<int:pk>/',CarUpdateDelete.as_view(),name='car-detail'),
    path('bookings/',BookingView.as_view(),name='booking-list-create'),
    path('bookings/<int:pk>/', BookingCancel.as_view(), name='booking-cancel'),
    path('reviews/',ReviewView.as_view(),name='review-list-create'),
]