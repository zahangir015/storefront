from django.urls import path
from . import views

app_name = 'tags'

urlpatterns = [
    path('add/<str:app_label>/<str:model_name>/<int:object_id>/', views.add_tag, name='add'),
    path('remove/<str:app_label>/<str:model_name>/<int:object_id>/', views.remove_tag, name='remove'),
]
