from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Category, PaymentDetails, Timer, Note, Task, Configuration
from testapp.serializers import CategorySerializer, PaymentDetailsSerializer, TimerSerializer, NoteSerializer, TaskSerializer, ConfigurationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.category = Category.objects.create(name="Test Category", color="red")
        self.payment_details = PaymentDetails.objects.create(paymentPerHour=10.50, paymentForCompletion=50.00)
        self.timer = Timer.objects.create(currentTime=datetime.timedelta(hours=1))
        self.note = Note.objects.create(content="Test Note")
        self.task = Task.objects.create(name="Test Task", category=self.category, timer=self.timer, paymentDetails=self.payment_details)

    def test_category_serializer_valid_data(self):
        data = {'name': 'Valid Category', 'color': 'blue'}
        serializer = CategorySerializer(data=data)
        self.assertTrue(serializer.is_valid())
        category = serializer.save()
        self.assertEqual(category.name, 'Valid Category')
        self.assertEqual(category.color, 'blue')

    def test_category_serializer_invalid_data(self):
        data = {'name': ''}
        serializer = CategorySerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)

    def test_task_serializer_valid_data(self):
        data = {
            'name': 'Valid Task',
            'category_id': self.category.id,
        }
        serializer = TaskSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        task = serializer.save()
        self.assertEqual(task.name, 'Valid Task')
        self.assertEqual(task.category, self.category)

    def test_task_serializer_invalid_data(self):
        data = {}
        serializer = TaskSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)

    def test_task_serializer_valid_update(self):
        data = {
            'name': 'Updated Task Name'
        }
        serializer = TaskSerializer(self.task, data=data, partial=True)
        self.assertTrue(serializer.is_valid())
        updated_task = serializer.save()
        self.assertEqual(updated_task.name, 'Updated Task Name')

    def test_payment_details_serializer_valid_data(self):
         data = {'paymentPerHour': 20.00, 'paymentForCompletion': 100.00, 'isPaid': True, 'terms': 'valid terms', 'paymentNote': 'valid note'}
         serializer = PaymentDetailsSerializer(data=data)
         self.assertTrue(serializer.is_valid())
         payment_details = serializer.save()
         self.assertEqual(payment_details.paymentPerHour, 20.00)
         self.assertEqual(payment_details.terms, 'valid terms')

    def test_timer_serializer_valid_data(self):
        data = {'currentTime': '01:30:00'}
        serializer = TimerSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        timer = serializer.save()
        self.assertEqual(timer.currentTime, datetime.timedelta(hours=1, minutes=30))

    def test_note_serializer_valid_data(self):
        data = {'content': 'valid note content'}
        serializer = NoteSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        note = serializer.save()
        self.assertEqual(note.content, 'valid note content')

    def test_configuration_serializer_valid_data(self):
        data = {'menuAppearance': 'dark', 'toolbarAppearance': 'light'}
        serializer = ConfigurationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        configuration = serializer.save()
        self.assertEqual(configuration.menuAppearance, 'dark')
        self.assertEqual(configuration.toolbarAppearance, 'light')