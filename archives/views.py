"""Views module for archives."""

from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.contrib import messages
from django.urls import reverse_lazy
from .forms import ArtistForm, AlbumForm, SongForm
from .models import Artist, Album, Song

# pylint: disable=too-many-ancestors


class HomeView(ListView):
    """Homepage view class."""
    model = Artist
    template_name = "home.html"
    context_object_name = "artist_all_data"


class ArtistCreateView(CreateView):
    """Artist create page view class."""
    template_name = "artist_create.html"
    form_class = ArtistForm

    def form_valid(self, form):
        """Overriding form_valid method."""
        messages.add_message(self.request, messages.SUCCESS, "Artist created")
        return super().form_valid(form)


class ArtistReadView(DetailView):
    """Artist read page view class."""
    model = Artist
    template_name = "artist_read.html"


class ArtistUpdateView(UpdateView):
    """Artist update page view class."""
    model = Artist
    template_name = "artist_update.html"
    form_class = ArtistForm

    def form_valid(self, form):
        """Overriding form_valid method."""
        messages.add_message(self.request, messages.SUCCESS, "Artist updated")
        return super().form_valid(form)


class ArtistDeleteView(DeleteView):
    """Artist delete page view class."""
    model = Artist
    template_name = "artist_delete.html"

    def get_success_url(self):
        """Overriding get_success_url method."""
        success_url = reverse_lazy("archives:home")
        return success_url


class AlbumCreateView(CreateView):
    """Album create page view class."""
    template_name = "album_create.html"
    form_class = AlbumForm

    def get_initial(self):
        """Overriding get_initial method."""
        return {"artist": Artist.objects.get(pk=self.kwargs["pk"])}

    def form_valid(self, form):
        """Overriding form_valid method."""
        messages.add_message(self.request, messages.SUCCESS, "Album created")
        return super().form_valid(form)


class AlbumReadView(DetailView):
    """Album read page view class."""
    model = Album
    template_name = "album_read.html"


class AlbumUpdateView(UpdateView):
    """Album update page view class."""
    model = Album
    template_name = "album_update.html"
    form_class = AlbumForm

    def form_valid(self, form):
        """Overriding form_valid method."""
        messages.add_message(self.request, messages.SUCCESS, "Album updated")
        return super().form_valid(form)


class AlbumDeleteView(DeleteView):
    """Album delete page view class."""
    model = Album
    template_name = "album_delete.html"

    def get_success_url(self):
        """Overriding get_success_url method."""
        success_url = reverse_lazy("archives:artist_read", kwargs={"pk": self.object.artist.pk})
        return success_url


class SongCreateView(CreateView):
    """Song create page view class."""
    template_name = "song_create.html"
    form_class = SongForm

    def get_initial(self):
        """Overriding get_initial method."""
        return {"album": Album.objects.get(pk=self.kwargs["pk"])}

    def get_success_url(self):
        """Overriding get_success_url method."""
        success_url = reverse_lazy("archives:album_read", kwargs={"pk": self.object.album.pk})
        return success_url

    def form_valid(self, form):
        """Overriding form_valid method."""
        messages.add_message(self.request, messages.SUCCESS, "Song created")
        return super().form_valid(form)


class SongUpdateView(UpdateView):
    """Song update page view class."""
    model = Song
    template_name = "song_update.html"
    form_class = SongForm

    def get_success_url(self):
        """Overriding get_success_url method."""
        success_url = reverse_lazy("archives:album_read", kwargs={"pk": self.object.album.pk})
        return success_url

    def form_valid(self, form):
        """Overriding form_valid method."""
        messages.add_message(self.request, messages.SUCCESS, "Song updated")
        return super().form_valid(form)


class SongDeleteView(DeleteView):
    """Song delete page view class."""
    model = Song
    template_name = "song_delete.html"

    def get_success_url(self):
        """Overriding get_success_url method."""
        success_url = reverse_lazy("archives:album_read", kwargs={"pk": self.object.album.pk})
        return success_url
