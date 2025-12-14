from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name = 'home'),
    path('about-us', views.about, name = 'about'),
    path('create-task', views.create, name = 'create'),
    path('sign-in', views.signIn, name = 'sign-in'),
    path('sign-up', views.signUp, name = 'sign-up')
]
