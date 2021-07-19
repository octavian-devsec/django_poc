"""Models module."""

from django.db import models
from django.urls import reverse
from django.utils import timezone

# pylint: disable=too-few-public-methods


class IntegerRangeField(models.IntegerField):
    """Subclassing IntegerField model to allow min and max."""
    def __init__(self, verbose_name=None, name=None, min_value=None, max_value=None, **kwargs):
        """Overriding init method."""
        self.min_value = min_value
        self.max_value = max_value
        super().__init__(verbose_name, name, **kwargs)

    def formfield(self, **kwargs):
        """Overriding formfield method."""
        defaults = {"min_value": self.min_value, "max_value": self.max_value}
        return super().formfield(**defaults)


class Country(models.Model):
    """Country class."""
    name = models.CharField(null=False, blank=False, unique=True, max_length=128)
    
    def __str__(self):
        """String representation of country object."""
        return f"{self.name}"

    class Meta:
        """Meta class for country object."""
        verbose_name_plural = "countries"


class Genre(models.Model):
    """Genre class."""
    name = models.CharField(null=False, blank=False, unique=True, max_length=128)

    def __str__(self):
        """String representation of genre object."""
        return f"{self.name}"


class AlbumType(models.Model):
    """AlbumType class."""
    name = models.CharField(null=False, blank=False, unique=True, max_length=128)

    def __str__(self):
        """String representation of albumtype object."""
        return f"{self.name}"


class Artist(models.Model):
    """Artist class."""
    name = models.CharField(null=False, blank=False, max_length=128)
    country = models.ForeignKey(Country, null=False, blank=False,
        on_delete=models.CASCADE, related_name="artists")
    genre = models.ForeignKey(Genre, null=False, blank=False,
        on_delete=models.CASCADE, related_name="artists")

    def get_absolute_url(self):
        """Get url of artist page to be used in redirects in views."""
        return reverse("archives:artist_read", kwargs={"pk": self.pk})

    def __str__(self):
        """String representation of artist object."""
        return f"{self.name}"

    class Meta:
        """Meta class for Artist model."""
        unique_together = ("name", "country")


class Album(models.Model):
    """Album class."""
    title = models.CharField(null=False, blank=False, max_length=128)
    artist = models.ForeignKey(Artist, null=False, blank=False,
        on_delete=models.CASCADE, related_name="albums")
    year = IntegerRangeField(min_value=0, max_value=timezone.now().year)
    album_type = models.ForeignKey(AlbumType, null=False, blank=False,
        on_delete=models.CASCADE, related_name="albums")

    def get_absolute_url(self):
        """Get url of album page to be used in redirects in views."""
        return reverse("archives:album_read", kwargs={"pk": self.pk})

    def __str__(self):
        return f"{self.artist} - {self.title} ({self.year}) [{self.album_type}]"

    class Meta:
        """Meta class for Album model."""
        unique_together = ("artist", "title", "year")


class Song(models.Model):
    """Song class."""
    track_no = IntegerRangeField(min_value=1)
    title = models.CharField(null=False, blank=False, max_length=512)
    album = models.ForeignKey(Album, null=False, blank=False,
        on_delete=models.CASCADE, related_name="songs")
    duration = models.DurationField(null=False, blank=False)

    def __str__(self):
        return f"{self.track_no:02} - {self.title}"

    class Meta:
        """Meta class for Song model."""
        unique_together = ("track_no", "album")
