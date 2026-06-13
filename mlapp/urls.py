from django.urls import path
from mlapp import views

urlpatterns = [

    path('', views.home),
    path('upload/', views.upload),
    path('run/', views.run_algorithm),

]