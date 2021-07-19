"""Forms module."""

from django import forms
from .models import Album, Artist, Song

#pylint: disable=too-few-public-methods


class ArtistForm(forms.ModelForm):
    """ArtistForm class."""
    class Meta:
        """Meta class for ArtistForm."""
        model = Artist
        fields = ["name", "country", "genre"]


class AlbumForm(forms.ModelForm):
    """AlbumForm class."""
    class Meta:
        """Meta class for AlbumForm."""
        model = Album
        fields = ["title", "artist", "year", "album_type"]
        widgets = {"artist": forms.HiddenInput}


class SongForm(forms.ModelForm):
    """SongForm class."""
    class Meta:
        """Meta class for SongForm."""
        model = Song
        fields = ["track_no", "album", "title", "duration"]
        widgets = {
            "album": forms.HiddenInput,
            "duration": forms.TextInput(attrs={"placeholder": "mm:ss"})
        }
