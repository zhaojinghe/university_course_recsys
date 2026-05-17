from django.urls import path
from . import views_web

app_name = "reviews"
urlpatterns = [
    path("course/<int:course_id>/reviews/", views_web.review_list, name="list"),
]
