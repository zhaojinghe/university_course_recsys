from django.urls import path
from . import views_api

app_name = "users_api"
urlpatterns = [
    path("auth/login/", views_api.admin_login),
    path("auth/logout/", views_api.admin_logout),
    path("auth/whoami/", views_api.admin_whoami),
    path("users/", views_api.user_list),
    path("users/<int:pk>/", views_api.user_detail),
]
