# MyCatSpace App

**Live demo:** https://mycatspace-dwhjasgkegesb7g7.italynorth-01.azurewebsites.net

The foundation of an app for finding an experience with rescued cats where customers are also able to
share their memories of this dream space with others. Besides having a great time they can adopt a new friend.

## Prerequisites

- Python 3.12+.
- A running PostgreSQL server.

## Environment variables & credentials

- The required environment variables are listed in `.env.example` (`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, etc.). 
- To generate a `SECRET_KEY`, run `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`
- Image uploads use `Cloudinary`. Create a free account and fill in the `CLOUDINARY_*` variables in `.env`.
  Optional: without valid Cloudinary keys the app still runs and all pages work, but uploading an image (memory or profile picture) is unavailable: the form shows a friendly error message instead.
- Emails get sent via `Mailjet`. Create a free account and fill in the `MAILJET_*` variables in `.env`.
  Optional: without Mailjet keys, registration still works (the welcome email is skipped) and password reset emails are printed to the console instead of being sent.

## How to install and run

1. Clone the repo 
2. Virtual environment: `python -m venv .venv`
3. Activate the environment: `.venv\Scripts\activate` on Windows, `source .venv/bin/activate` on macOS/Linux. 
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and fill it in.
6. Create the PostgreSQL database. Then run migrations: `python manage.py migrate`
7. Load the user groups and their permissions: `python manage.py loaddata groups.json`
8. To create a superuser, run `python manage.py createsuperuser`
9. Run: `python manage.py runserver`
10. Open http://127.0.0.1:8000/
11. Run the tests: `python manage.py test`
12. To preview the custom 404 and 500 pages, set `DEBUG=False` in `.env` and run `python manage.py runserver --insecure`. Set it back to True afterward. 
13. For reviewing user groups/ permissions on live demo you can use the test accounts provided below.

## Deployment

 - Hosted on Azure App Service.
 - Deploys automatically on push to main via `.github/workflows/main_mycatspace.yml`.
 - Production env vars live in the App Service settings, not in a .env file.
 - Static files are served by WhiteNoise and media files by Cloudinary.

## Apps

1. cats - used for managing CRUD operations with cats. CUD restricted to authorized users: managers.
2. experiences - used for managing CRUD operations with experiences. CUD restricted to authorized users: managers.
3. teammates - used for managing CRUD operations with teammates. CUD restricted to authorized users: managers.
4. memories - used for managing CRUD operations with memories. CUD restricted to: authors of the post (owners), moderators and managers. Same applies to related comments.
5. accounts - used for users and profiles. Handling registration, login, logout. CUD restricted to owners and authorized managers (see Groups) 

Regular users need no group: they can create an account, memories and comments as well as manage only their own. Additionally, 
customers can save (and unsave) their favourite experiences.

## Groups

Loaded from `groups.json` (step 7). Assign users to a group in the admin panel.
- **Managers**: run the space. Full CRUD for cats, experiences and teammates; can edit or delete any memory and comment; 
can view and edit user profiles.
- **Moderators**: keep the community friendly. Can edit or delete any memory and comment.

Note: Only a superuser can delete other accounts.

## Test accounts (step 13)

| Role | Username | Email | Password |
|---|---|---|---|
| Regular user | `test_user` | test_user@example.com | `testpassword1` |
| Moderator | `test_moderator` | test_moderator@example.com | `testpassword2` |
| Manager | `test_manager` | test_manager@example.com | `testpassword3` |

Note: test_manager also has been granted access to admin (is_staff). Credentials will be changed after revision.

## Features
- CBV, models, forms, validations, template tags, filters, search functionality, pagination
- FBV, extended user (incl. required email), authentication & authorization, signal, tests, etc.   

## Extra Features

Phone Number Validation: Implemented international phone number validation using `django-phonenumber-field` to ensure
that the submitted phone numbers follow valid numbering formats and are stored consistently.

Google Maps Integration: Embedded Google Maps using an iframe to display the location and help customers find the
address easily.

Mailjet Integration: Welcome emails get automatically sent upon successful registration (Mailjet API), and password reset emails are sent via Mailjet SMTP.

Async + API call: Home page with an async view that fetches a random cat fact from the external `catfact.ninja` API 
concurrently with its database queries via `asyncio.gather`.

RESTful APIs: with CUD restricted to managers on Cats (and potentially on future partners) 

| Endpoint | Methods | Permissions                                                                                  |
|---|---|----------------------------------------------------------------------------------------------|
| `/cats/api/` | GET, POST | GET: everyone. POST: users with `cats.add_cat` (Managers)                                    |
| `/cats/api/<id>/` | GET, PUT, PATCH, DELETE | GET: everyone. PUT, PATCH, DELETE: users with `cats.change_cat` / `cats.delete_cat` (Managers) |

To try the write methods, log in on the site as a manager (e.g. `test_manager`) and open `/cats/api/` in the same browser:
DRF's browsable API uses your session login.

## Disclaimer

2 of the images and part of the CSS are generated with AI help.

## Credits

Special thanks to _Mena_ and _Georgi_ for the encouragement and support.
