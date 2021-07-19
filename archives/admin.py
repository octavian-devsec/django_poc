"""Admin module."""

from django.contrib import admin
from .models import Genre, AlbumType, Country

admin.site.register(Genre)
admin.site.register(AlbumType)
admin.site.register(Country)
