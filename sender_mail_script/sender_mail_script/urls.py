
from django.contrib import admin
from django.urls import path
from mail_app.views import create_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',create_view ),
]
