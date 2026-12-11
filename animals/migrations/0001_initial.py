from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Animal",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100, unique=True)),
                ("scientific_name", models.CharField(blank=True, max_length=150)),
                ("slug", models.SlugField(max_length=120, unique=True)),
                ("summary", models.CharField(help_text="A short introduction for animal cards.", max_length=240)),
                ("description", models.TextField(help_text="A longer overview of this animal.")),
                ("continent", models.CharField(help_text="Where in the world can it be found?", max_length=80)),
                ("habitat", models.CharField(max_length=120)),
                ("diet", models.CharField(max_length=120)),
                ("conservation_status", models.CharField(choices=[("LC", "Least concern"), ("NT", "Near threatened"), ("VU", "Vulnerable"), ("EN", "Endangered"), ("CR", "Critically endangered"), ("DD", "Data deficient")], default="LC", max_length=2)),
                ("image_url", models.URLField(blank=True, help_text="Optional link to an animal photo.")),
                ("featured", models.BooleanField(default=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"verbose_name_plural": "animals", "ordering": ["name"]},
        ),
    ]
