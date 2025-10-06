accuknox/
├── README.md
├── Q1_signal_sync.py             # Signals synchronous example
├── Q2_signal_thread.py           # Signals same-thread example
├── Q3_signal_transaction.py      # Signals transaction example
└── rectangle_class.py            # Python Rectangle class example



---

## Django Signals

### Question 1: Are Django signals executed synchronously or asynchronously by default?
**Answer:** Django signals are synchronous by default. This means that the code sending the signal waits until all receivers have finished executing.

### Question 2: Do Django signals run in the same thread as the caller?
**Answer:** Yes, signals run in the same thread as the caller.

### Question 3: Do Django signals run in the same database transaction as the caller by default?
**Answer:** Yes, signals execute inside the caller’s database transaction. If the transaction is rolled back, changes performed by the signal are also rolled back.

---

## Python Custom Classes – Rectangle

### Question: Create a Rectangle class that allows iteration over its length and width.
**Answer:** You can implement an iterable class using `__iter__` and `yield`. This allows iteration over the rectangle's properties in a Pythonic way.




### How to Run This Project
## Prerequisites

1. Python 3.x installed

2. Django installed (pip install django)

3. Run them using python Q1_signal_sync.py (name of the file.py)




## About Me

Hi! My name is Jayanth Kumar. I've done MCA from AKNU Kakinada. I am passionate about Python, Django, and full-stack development, and I enjoy building projects to strengthen my practical skills.
I am still learning Django and Python and am eager to grow as a backend developer. This project demonstrates some beginner-friendly examples to show my understanding of Django signals and Python classes.


### Assignment Overview

This assignment demonstrates my understanding of Django signals and Python custom classes.
It contains beginner-friendly examples covering:

Synchronous behavior of Django signals

Thread execution of Django signals

Transaction behavior of Django signals

Python class iteration using __iter__ and yield