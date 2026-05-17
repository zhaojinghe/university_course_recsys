from django.urls import path
from . import views_web

app_name = "community"
urlpatterns = [
    path("community/", views_web.post_list, name="list"),
    path("community/<int:pk>/", views_web.post_detail, name="detail"),
    path("community/<int:post_id>/reply/", views_web.reply_submit, name="reply"),
]
