from django.urls import path
from .views import UserPreferencesView, UsersView

urlpatterns = [
    path("preferences/", UserPreferencesView.as_view({"get": "list", "post": "create"})),
    path("preferences/<int:pk>/", UserPreferencesView.as_view({"get": "retrieve", "patch": "partial_update", "put": "update", "delete": "destroy"})),
    path("users/", UsersView.as_view()),
    path("users/<int:pk>/", UsersView.as_view())
]