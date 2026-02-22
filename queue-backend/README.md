Django Notification Webhook

This small Django service accepts POST notifications from the frontend and forwards them to SendGrid (email) or Twilio (SMS).

Quick start (local):

1. Create a Python virtualenv and activate it

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# mac / linux
source .venv/bin/activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in this folder with the following variables:

```
DJANGO_SECRET_KEY=replace-me
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
SENDGRID_API_KEY=your_sendgrid_api_key
DEFAULT_FROM_EMAIL=Gov <no-reply@yourdomain.com>
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_FROM=+1234567890
```

4. Run migrations and start server

```bash
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

5. Configure the frontend: set `VITE_NOTIFICATION_ENDPOINT` to `http://localhost:8000/api/notify/` in `queue-system/.env` or your environment.

Notes:
- This is a minimal scaffold. For production, secure secret keys, enable HTTPS, and configure proper mail/SMS providers and rate-limiting.
- You can adapt the `/api/notify/` endpoint to your provider's logic.
