from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination

from django.contrib.auth.models import Permission
from django.db.models import Prefetch
from .models import UserPreference, User
from .serializers import UserPreferenceSerializer, UserPreferenceDetailsSerializer, UserSerializer


class UserPreferencesView(ModelViewSet):
    queryset = UserPreference.objects.all().select_related("user").prefetch_related("permissions")
    def get_serializer_class(self):
        return UserPreferenceDetailsSerializer
    
class UsersView(APIView):
    def get(self, request, *args, **kwargs):
        pk = kwargs.get("pk", None)

        queryset = UserPreference.objects.all().select_related("user").prefetch_related("permissions")

        if not pk:
            paginator = PageNumberPagination()
            page = paginator.paginate_queryset(queryset, request, self)
            serializer = UserPreferenceDetailsSerializer(page, many=True)
            return paginator.get_paginated_response(serializer.data)
        else:
            queryset = queryset.filter(id=pk)
            if queryset.exists():
                serializer = UserPreferenceDetailsSerializer(queryset.first())
                return Response(serializer.data)
            
            return Response(status=status.HTTP_404_NOT_FOUND)
        
    
    def post(self, request):
        data = request.data
        print(data)
        return Response(data, status=status.HTTP_400_BAD_REQUEST)