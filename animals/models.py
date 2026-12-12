import re
from urllib.parse import parse_qs, urlparse

from django.db import models
from django.urls import reverse


class Animal(models.Model):
    class ConservationStatus(models.TextChoices):
        LEAST_CONCERN = "LC", "Least concern"
        NEAR_THREATENED = "NT", "Near threatened"
        VULNERABLE = "VU", "Vulnerable"
        ENDANGERED = "EN", "Endangered"
        CRITICALLY_ENDANGERED = "CR", "Critically endangered"
        DATA_DEFICIENT = "DD", "Data deficient"

    name = models.CharField(max_length=100, unique=True)
    scientific_name = models.CharField(max_length=150, blank=True)
    slug = models.SlugField(max_length=120, unique=True)
    summary = models.CharField(max_length=240, help_text="A short introduction for animal cards.")
    description = models.TextField(help_text="A longer overview of this animal.")
    continent = models.CharField(max_length=80, help_text="Where in the world can it be found?")
    habitat = models.CharField(max_length=120)
    diet = models.CharField(max_length=120)
    conservation_status = models.CharField(
        max_length=2, choices=ConservationStatus.choices, default=ConservationStatus.LEAST_CONCERN
    )
    image_url = models.URLField(blank=True, help_text="Optional link to an animal photo.")
    video_url = models.URLField(
        blank=True,
        help_text="Optional YouTube or Vimeo link to feature on this animal's page.",
    )
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "animals"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("animals:detail", kwargs={"slug": self.slug})

    @property
    def video_embed_url(self):
        """Return a safe embed URL for supported YouTube and Vimeo links."""
        if not self.video_url:
            return ""

        parsed = urlparse(self.video_url)
        if parsed.scheme not in {"http", "https"}:
            return ""

        host = (parsed.hostname or "").lower()
        video_id = ""
        youtube_hosts = {
            "youtube.com", "www.youtube.com", "m.youtube.com",
            "youtube-nocookie.com", "www.youtube-nocookie.com",
        }
        if host in youtube_hosts:
            if parsed.path == "/watch":
                video_id = parse_qs(parsed.query).get("v", [""])[0]
            else:
                parts = [part for part in parsed.path.split("/") if part]
                if len(parts) == 2 and parts[0] in {"embed", "shorts", "live"}:
                    video_id = parts[1]
        elif host in {"youtu.be", "www.youtu.be"}:
            video_id = parsed.path.strip("/").split("/")[0]

        if re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
            return f"https://www.youtube-nocookie.com/embed/{video_id}"

        if host in {"vimeo.com", "www.vimeo.com", "player.vimeo.com"}:
            parts = [part for part in parsed.path.split("/") if part]
            if host == "player.vimeo.com" and len(parts) == 2 and parts[0] == "video":
                parts = [parts[1]]
            if len(parts) == 1 and parts[0].isdigit():
                return f"https://player.vimeo.com/video/{parts[0]}"

        return ""
