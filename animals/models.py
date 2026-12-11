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
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "animals"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("animals:detail", kwargs={"slug": self.slug})
