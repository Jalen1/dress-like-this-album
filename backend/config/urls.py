from django.contrib import admin
from django.urls import path
from albums.views import search_albums


urlpatterns = [
    path("admin/", admin.site.urls),
    path("albums", search_albums),
]