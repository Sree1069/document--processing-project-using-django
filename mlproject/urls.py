from django.contrib import admin
from django.urls import path
from mlapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    path('', views.home),        # HOME PAGE
    path('upload/', views.upload),
    path('run/', views.run_algorithm),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)