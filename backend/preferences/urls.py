from django.urls import path
from .views import UserPreferencesView, UsersView

urlpatterns = [
    # User Preferences endpoints
    path("preferences/", UserPreferencesView.as_view({"get": "retrieve", "patch": "partial_update"})),
    # User endpoints
    path("users/", UsersView.as_view()),
    path("users/<int:pk>/", UsersView.as_view())
]