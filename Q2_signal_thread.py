import threading
from django.dispatch import Signal, receiver

# Make a signal
greet_signal = Signal()

@receiver(greet_signal)
def greet_listener(sender, **kwargs):
    print("Receiver running in thread:", threading.current_thread().name)

print("Sender running in thread:", threading.current_thread().name)
greet_signal.send(sender=None)