# Superauth — Django Authentication & Chat

A Django web app that covers a full sign-in flow: email sign-up and login, Google, Microsoft and Apple social login, email verification, user profiles and a dashboard. Signed-in users also get a chat interface with saved conversations.

## Features

- **Email accounts:** sign up, log in and log out with django-allauth.
- **Social login:** Google, Microsoft and Apple providers.
- **Email verification:** one-time codes sent by email (printed to the console in development).
- **User profiles:** phone number, profile picture and bio, with an edit page.
- **Dashboard** for signed-in users.
- **Chat:** multiple chat sessions per user with a sidebar, saved message history, and new and delete session actions. Replies currently come from a simple rule-based responder, as a placeholder for a real AI model.

## Tech stack

| Area | Tools |
| --- | --- |
| Backend | Python, Django, django-allauth |
| Frontend | Django templates |
| Database | SQLite |

## Project structure

```
authentication/   project settings and URLs
users/            profiles and email verification
chat/             chat sessions and messages
templates/        account, users, chat and dashboard pages
```

## Run locally

Needs Python 3.10 or newer.

```bash
git clone https://github.com/Richazzer/Authentication.git
cd Authentication
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install django "django-allauth[socialaccount]" pillow
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

To use social login, add each provider's client ID and secret as a **Social application** in the Django admin (`/admin/`).

## Status

Learning project, built in 2025. Next steps would be moving settings to environment variables and connecting the chat to a real AI model.

## Author

**Raphael Joseph (Rizz)** — AI engineer and Business Information Technology student, University of Dar es Salaam. GitHub: [@Richazzer](https://github.com/Richazzer)
