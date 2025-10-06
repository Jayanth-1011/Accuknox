from django.db import models, transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

# A simple model
class Book(models.Model):
    title = models.CharField(max_length=100)

# Receiver that reacts when a Book is saved
@receiver(post_save, sender=Book)
def on_book_saved(sender, instance, **kwargs):
    print("Signal: Book saved with title =", instance.title)

# Testing transaction behavior
try:
    with transaction.atomic():
        Book.objects.create(title="Signal Book Example")
        print("Book created, now raising error...")
        raise ValueError("Simulated failure!")
except:
    print("Transaction rolled back!")

print("Books in DB:", list(Book.objects.values_list("title", flat=True)))
