from django.dispatch import Signal, receiver

# Create a signal
work_done = Signal()

# Receiver (listener function)
@receiver(work_done)
def say_hello(sender, **kwargs):
    print("Signal received: Doing some work...")

print("Before sending signal")
work_done.send(sender=None)
print("After sending signal")
