from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Category, PaymentDetails, Timer, Note, Task, Configuration
import datetime
from django.utils import timezone


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_category_model_creation(self):
        category = Category.objects.create(name="Test Category", color="red")
        self.assertEqual(str(category), "Test Category")

    def test_payment_details_model_creation(self):
        payment_details = PaymentDetails.objects.create(paymentPerHour=10.50, paymentForCompletion=50.00, isPaid=True, terms="Test Terms", paymentNote="Test Note")
        self.assertEqual(str(payment_details), "Payment Details (Paid: True)")

    def test_timer_model_creation(self):
        timer = Timer.objects.create(currentTime=datetime.timedelta(hours=1, minutes=30, seconds=15))
        self.assertEqual(str(timer), "1:30:15")

    def test_note_model_creation(self):
        note = Note.objects.create(content="Test Note Content")
        self.assertEqual(str(note), "Test Note Content")

    def test_task_model_creation(self):
        category = Category.objects.create(name="Test Category")
        timer = Timer.objects.create(currentTime=datetime.timedelta(hours=1))
        payment_details = PaymentDetails.objects.create()
        note1 = Note.objects.create(content="Note 1")
        note2 = Note.objects.create(content="Note 2")
        task = Task.objects.create(name="Test Task", category=category, timer=timer, paymentDetails=payment_details)
        task.notes.add(note1, note2)

        self.assertEqual(str(task), "Test Task")
        self.assertEqual(task.category.name, "Test Category")
        self.assertEqual(task.timer.currentTime, datetime.timedelta(hours=1))
        self.assertEqual(task.notes.count(), 2)

    def test_configuration_model_creation(self):
        configuration = Configuration.objects.create()
        self.assertEqual(str(configuration), "Configuration")