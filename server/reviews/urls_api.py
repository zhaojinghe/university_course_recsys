from django.urls import path
from . import views_api
app_name = "reviews_api"
urlpatterns = [
    path("reviews/", views_api.review_list),
    path("reviews/<int:pk>/", views_api.review_detail),
]
