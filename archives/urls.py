"""Urls module for archives app."""

from django.urls import path
from . import views

app_name:str = "archives"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("artists/create/", views.ArtistCreateView.as_view(), name="artist_create"),
    path("artists/<int:pk>/read/", views.ArtistReadView.as_view(), name="artist_read"),
    path("artists/<int:pk>/update/", views.ArtistUpdateView.as_view(), name="artist_update"),
    path("artists/<int:pk>/delete/", views.ArtistDeleteView.as_view(), name="artist_delete"),
    path("artists/<int:pk>/albums/create/", views.AlbumCreateView.as_view(), name="album_create"),
    path("albums/<int:pk>/read/", views.AlbumReadView.as_view(), name="album_read"),
    path("albums/<int:pk>/update/", views.AlbumUpdateView.as_view(), name="album_update"),
    path("albums/<int:pk>/delete/", views.AlbumDeleteView.as_view(), name="album_delete"),
    path("albums/<int:pk>/songs/create/", views.SongCreateView.as_view(), name="song_create"),
    path("songs/<int:pk>/update/", views.SongUpdateView.as_view(), name="song_update"),
    path("songs/<int:pk>/delete/", views.SongDeleteView.as_view(), name="song_delete")
]
