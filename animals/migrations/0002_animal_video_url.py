from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("animals", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="animal",
            name="video_url",
            field=models.URLField(
                blank=True,
                help_text="Optional YouTube or Vimeo link to feature on this animal's page.",
            ),
        ),
    ]
