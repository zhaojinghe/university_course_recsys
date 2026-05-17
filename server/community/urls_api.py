from django.urls import path
from . import views_api
app_name = "community_api"
urlpatterns = [
    path("posts/", views_api.post_list),
    path("posts/<int:pk>/", views_api.post_detail),
    path("replies/", views_api.reply_list),
    path("replies/<int:pk>/", views_api.reply_detail),
]
