from django.urls import path
from . import views

app_name = 'likes'

urlpatterns = [
    path('toggle/<str:app_label>/<str:model_name>/<int:object_id>/', views.toggle_like, name='toggle'),
    path('count/<str:app_label>/<str:model_name>/<int:object_id>/', views.like_count, name='count'),
]
