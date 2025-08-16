import os
import django
import random
from faker import Faker

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Infosystem.settings')
django.setup()

from testapp.models import students   # <-- change 'myapp' to your app name

fake = Faker()

def populate(n):
    for i in range(n):
        frollno = fake.unique.random_int(min=1, max=999)
        fname = fake.name()
        fdob = fake.date_of_birth(minimum_age=18, maximum_age=25)  # gives a date
        fmarks = random.randint(1, 100)
        femail = fake.unique.email()

        students.objects.get_or_create(
            rollno=frollno,
            name=fname,
            dob=fdob,
            marks=fmarks,
            email=femail,
        )

if __name__ == "__main__":
    populate(10)   # insert 30 records
    print("✅ Database populated with 30 students!")
