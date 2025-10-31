from django import views
from django.urls import path
from . import views

urlpatterns=[
    path('', views.home,name="index"),
    path('contact/',views.contact,name="contact"),
    path('home/',views.home,name="home"),
    path('about/',views.about,name="about"),
    path('add-room/',views.addRoom,name="add-room"),
    path('login/',views.login,name="login"),
    path('rooms/',views.rooms,name="rooms"),
    path('signup/',views.signup,name="signup"),
    path('room/<int:room_id>/', views.roomDetail, name="roomDetail"),
    path('adminpage/', views.adminPage, name="adminPage"),
    path('delete-room/<int:room_id>/', views.deleteRoom, name="deleteRoom"),
    path('profile/', views.profile, name="profile"),
    
    
    ]