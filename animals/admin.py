from django.contrib import admin
from .models import Animal

admin.site.site_header = "Liberty Bell Zoo · Zoo Keeper Admin"
admin.site.site_title = "Liberty Bell Zoo Admin"
admin.site.index_title = "Manage your animal residents"


@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ("name", "continent", "conservation_status", "featured")
    list_filter = ("continent", "conservation_status", "featured")
    search_fields = ("name", "scientific_name", "habitat", "diet")
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("name",)
    fields = (
        "name", "scientific_name", "slug", "summary", "description", "continent",
        "habitat", "diet", "conservation_status", "image_url", "video_url", "featured",
    )
