# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from django.conf import settings
# from .models import User
# from hospital.models import Doctor, Patient

# @receiver(post_save, sender=settings.AUTH_USER_MODEL)
# def create_user_profile(sender, instance, created, **kwargs):
#     if created:
#         # create profile according to role
#         try:
#             if instance.role == 'doctor':
#                 # create Doctor profile if not exists
#                 Doctor.objects.create(user=instance, department='', specialization='')
#             elif instance.role == 'patient':
#                 Patient.objects.create(user=instance)
#         except Exception:
#             # avoid breaking user creation if hospital app tables not migrated yet
#             pass


from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import User
from hospital.models import Doctor, Patient

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.role == 'doctor':
            Doctor.objects.get_or_create(
                user=instance,
                defaults={
                    'full_name': instance.get_full_name() or instance.username,
                    'department': '',
                    'specialization': ''
                }
            )
        elif instance.role == 'patient':
            Patient.objects.get_or_create(
                user=instance,
                defaults={'full_name': instance.get_full_name() or instance.username}
            )

