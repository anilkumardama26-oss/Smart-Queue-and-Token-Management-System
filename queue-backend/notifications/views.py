from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
import os
from .models import NotificationLog
import json

# Providers
try:
    from sendgrid import SendGridAPIClient
    from sendgrid.helpers.mail import Mail
except Exception:
    SendGridAPIClient = None

try:
    from twilio.rest import Client as TwilioClient
except Exception:
    TwilioClient = None

class NotifyAPIView(APIView):
    """Accepts JSON payloads and forwards to SendGrid or Twilio based on channel."""

    def post(self, request):
        data = request.data
        to = data.get('to')
        channel = data.get('channel')
        subject = data.get('subject', 'Notification')
        message = data.get('message', '')

        if not to or not channel:
            return Response({'error': 'Missing "to" or "channel"'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            if channel == 'email':
                api_key = settings.SENDGRID_API_KEY
                if not api_key or not SendGridAPIClient:
                    # Simulate send for local testing
                    log = NotificationLog.objects.create(to=to, channel='email', subject=subject, message=message, status='simulated')
                    return Response({'status': 'simulated', 'provider': 'sendgrid', 'to': to}, status=status.HTTP_200_OK)

                mail = Mail(from_email=settings.DEFAULT_FROM_EMAIL, to_emails=to, subject=subject, plain_text_content=message)
                sg = SendGridAPIClient(api_key)
                resp = sg.send(mail)
                log = NotificationLog.objects.create(to=to, channel='email', subject=subject, message=message, status='sent', provider_response=str(resp.status_code))
                return Response({'status': 'sent', 'provider_status': resp.status_code}, status=status.HTTP_200_OK)

            elif channel == 'sms':
                sid = settings.TWILIO_ACCOUNT_SID
                token = settings.TWILIO_AUTH_TOKEN
                from_no = settings.TWILIO_FROM
                if not sid or not token or not from_no or not TwilioClient:
                    # Simulate send for local testing
                    log = NotificationLog.objects.create(to=to, channel='sms', message=message, status='simulated')
                    return Response({'status': 'simulated', 'provider': 'twilio', 'to': to}, status=status.HTTP_200_OK)

                client = TwilioClient(sid, token)
                msg = client.messages.create(body=message, from_=from_no, to=to)
                log = NotificationLog.objects.create(to=to, channel='sms', message=message, status='sent', provider_response=msg.sid)
                return Response({'status': 'sent', 'provider_sid': msg.sid}, status=status.HTTP_200_OK)

            else:
                return Response({'error': 'Unknown channel'}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
