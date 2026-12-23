from rest_framework import generics,status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from .models import *
from .serializer import  *
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema
class CategoryListCreate(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminUser]


class CategoryUpdateDelete(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminUser]
    
    
class CarListCreate(generics.ListCreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer



class CarUpdateDelete(generics.RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [IsAdminUser]
    
    

class BookingView(APIView):
    permission_classes = [IsAuthenticated]
    @extend_schema(request=BookingSerializer)
    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            car = serializer.validated_data['car']
            start = serializer.validated_data['start_date']
            end = serializer.validated_data['end_date']
            days = (end-start).days
            total_price = days * car.price_per_day
            serializer.save(user=request.user,total_price=total_price)
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def get(self, request):
        bookings = Booking.objects.filter(user=request.user)
        serializer = BookingSerializer(bookings,many=True)
        return Response(serializer.data,status = status.HTTP_200_OK)
    

class BookingCancel(APIView):
    def delete(self, request, pk):
        booking = Booking.objects.filter(id=pk,user=request.user).first()
        if booking is None:
            return Response({'error':'Booking not found'},status=status.HTTP_404_NOT_FOUND)
        booking.delete()
        return Response({'message':'Booking cancelled successfully'},status=status.HTTP_200_OK)
    
    
    
class ReviewView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        reviews = Review.objects.all()
        serializer = ReviewSerializer(reviews,many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)