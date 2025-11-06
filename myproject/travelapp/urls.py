from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('book/<int:dest_id>/', views.book_destination, name='book_destination'),
]