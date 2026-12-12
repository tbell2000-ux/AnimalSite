# Liberty Bell Zoo

A colorful Django zoo site for introducing visitors to Liberty Bell Zoo's animal residents. It includes a welcome page, animal collection with a native region filter, individual resident pages, and a zoo keeper admin editor.

## Run locally

From this folder, create and activate a virtual environment, then install Django:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata starter_animals
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` for Liberty Bell Zoo and `http://127.0.0.1:8000/admin/` to manage animal residents. The three starter animals are optional; omit the `loaddata` command if you want to begin with a blank collection. Add each resident's facts and an optional photo URL in the admin.

## Project map

- `animals/` contains the animal model, views, URLs, admin setup, migration, and starter fixture.
- `templates/` contains the shared layout, home page, collection, and detail page.
- `static/css/site.css` contains the responsive site styling.
- `geoanimals/` contains Django project settings and server configuration.

For a real deployment, set a private `SECRET_KEY`, turn off `DEBUG`, configure `ALLOWED_HOSTS`, and use a production database and static-file setup.
