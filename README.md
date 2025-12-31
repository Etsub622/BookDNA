## Quick Start
uv run ./manage.py migrate
uv run ./manage.py runserver

## What I Chose to Implement and Why
I chose to implement email validation and double opt-in confirmation for the beta waitlist. This includes:
- Validating email addresses using Django's EmailField
- Creating an unconfirmed waitlist entry in the database
- Sending a confirmation email using Django's `send_mail` framework
- Handling the confirmation link when users click it
- Marking users as confirmed in the database
- Three user-facing pages: home page with form, confirmation message page, and success page

I made this choice because email confirmation is a core requirement for a waitlist, ensuring only valid email addresses are added and users actively confirm their interest.


## What I Didn't Implement and Why

- Django Admin: Due to the limited time, the admin interface was intentionally removed. The database stores confirmed/unconfirmed status, but there's no admin interface to view it.
- SMTP Configuration: SMTP was not fully configured; instead, emails are printed to the console using Django's console email backend.
- Advanced UI Features: UI styling was kept minimal, and AI was used to speed up the design process, as the primary challenge I wanted to tackle was backend logic.


## Challenges and Learning

Although I am still gaining experience with Django, I had been learning and practicing Django between test project 1 and test project 2, which helped me become familiar with the project structure, app layout, and general workflow. I have implemented email verification flows in Node.js before, so the overall logic was familiar; the main challenge I encountered was adapting that logic to Django’s patterns and tools.

## References used:

https://www.geeksforgeeks.org/python/django-sign-up-and-login-with-confirmation-email-python/

https://www.youtube.com/watch?v=wB1qOExDsYY&t=574s