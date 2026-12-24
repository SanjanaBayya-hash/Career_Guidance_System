import json,urllib.request
from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend
class ResendBackend(BaseEmailBackend):
 def send_messages(self,email_messages):
  sent=0
  for message in email_messages:
   payload={'from':message.from_email or settings.DEFAULT_FROM_EMAIL,'to':message.to,'subject':message.subject,'text':message.body};req=urllib.request.Request('https://api.resend.com/emails',data=json.dumps(payload).encode(),headers={'Authorization':f'Bearer {settings.RESEND_API_KEY}','Content-Type':'application/json'},method='POST')
   try:
    with urllib.request.urlopen(req,timeout=10):sent+=1
   except Exception:
    if not self.fail_silently:raise
  return sent
