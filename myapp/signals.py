from django.db.models.signals import post_save
from django.core.mail import send_mail
from django.dispatch import receiver
from django.conf import settings
from .models import*


@receiver(post_save, sender=Myuser)
def message(sender, instance, created, **kwargs):
    if created:
        try:
            message_obj = Message.objects.first()
            if not message_obj:
                raise ValueError("No message content found.")

            if not instance.email:
                raise ValueError("User has no email address.")

            send_mail(
                subject=message_obj.topic,
                message=message_obj.news,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[instance.email],
                fail_silently=False
            )
            print(f"Welcome message sent to {instance.email}")

        except Exception as e:
            print("Error sending welcome message:")
            print(f"{type(e).__name__}: {e}")



def list_of_all_payment(sender,instance,created,*args,**kwargs):
    if instance.ordered:
        list_of_payment = List_of_all_payment.objects.create(myuser=instance.myuser,amount=instance.total_amount,verify_payment=instance.ordered)
        print(repr(list_of_payment.myuser))
    else:
        print('not avaialable')    
post_save.connect(list_of_all_payment,sender=Order)        