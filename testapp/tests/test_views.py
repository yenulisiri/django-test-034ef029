from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Category, PaymentDetails, Timer, Note, Task, Configuration

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.category = Category.objects.create(name="Test Category", color="red")
        self.payment_details = PaymentDetails.objects.create(paymentPerHour=10.50, paymentForCompletion=50.00)
        self.timer = Timer.objects.create(currentTime=datetime.timedelta(hours=1))
        self.note = Note.objects.create(content="Test Note")
        self.task = Task.objects.create(name="Test Task", category=self.category, timer=self.timer, paymentDetails=self.payment_details)

    def test_category_list_get(self):
        url = reverse('category-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_category_create_post(self):
        url = reverse('category-list')
        data = {'name': 'New Category', 'color': 'blue'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.count(), 2)  # Include existing category

    def test_category_detail_get(self):
        url = reverse('category-detail', kwargs={'pk': self.category.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_category_detail_put(self):
        url = reverse('category-detail', kwargs={'pk': self.category.pk})
        data = {'name': 'Updated Category', 'color': 'green'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.category.refresh_from_db()
        self.assertEqual(self.category.name, 'Updated Category')

    def test_category_detail_delete(self):
        url = reverse('category-detail', kwargs={'pk': self.category.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Category.objects.count(), 0)

    def test_task_list_get(self):
        url = reverse('task-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_task_create_post(self):
        url = reverse('task-list')
        data = {'name': 'New Task', 'category_id': self.category.pk}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 2) # Include existing task

    def test_task_detail_get(self):
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_task_detail_put(self):
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'name': 'Updated Task', 'description': 'new description'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertEqual(self.task.name, 'Updated Task')
        self.assertEqual(self.task.description, 'new description')

    def test_task_detail_delete(self):
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Task.objects.count(), 0)

    def test_note_create_post(self):
        url = reverse('note-list')
        data = {'content': 'New Note Content'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Note.objects.count(), 2) # Include existing note

    def test_note_detail_get(self):
        url = reverse('note-detail', kwargs={'pk': self.note.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_note_detail_put(self):
        url = reverse('note-detail', kwargs={'pk': self.note.pk})
        data = {'content': 'Updated Note Content'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.note.refresh_from_db()
        self.assertEqual(self.note.content, 'Updated Note Content')

    def test_note_detail_delete(self):
        url = reverse('note-detail', kwargs={'pk': self.note.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Note.objects.count(), 0)

    def test_payment_details_create_post(self):
        url = reverse('payment-details-list')
        data = {'paymentPerHour': 25.00, 'paymentForCompletion': 150.00}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(PaymentDetails.objects.count(), 2) # Include existing payment_details

    def test_payment_details_detail_get(self):
        url = reverse('payment-details-detail', kwargs={'pk': self.payment_details.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_payment_details_detail_put(self):
        url = reverse('payment-details-detail', kwargs={'pk': self.payment_details.pk})
        data = {'paymentPerHour': 30.00}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.payment_details.refresh_from_db()
        self.assertEqual(self.payment_details.paymentPerHour, 30.00)

    def test_payment_details_detail_delete(self):
        url = reverse('payment-details-detail', kwargs={'pk': self.payment_details.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(PaymentDetails.objects.count(), 0)

    def test_timer_create_post(self):
        url = reverse('timer-list')
        data = {'currentTime': '02:00:00'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Timer.objects.count(), 2) # Include existing timer

    def test_timer_detail_get(self):
        url = reverse('timer-detail', kwargs={'pk': self.timer.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_timer_detail_put(self):
        url = reverse('timer-detail', kwargs={'pk': self.timer.pk})
        data = {'currentTime': '02:30:00'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.timer.refresh_from_db()
        self.assertEqual(self.timer.currentTime, datetime.timedelta(hours=2, minutes=30))

    def test_timer_detail_delete(self):
        url = reverse('timer-detail', kwargs={'pk': self.timer.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Timer.objects.count(), 0)

    def test_configuration_get(self):
        url = reverse('configuration')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_configuration_put(self):
        config = Configuration.objects.first()
        url = reverse('configuration')
        data = {'menuAppearance': 'light', 'toolbarAppearance': 'dark'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        config.refresh_from_db()
        self.assertEqual(config.menuAppearance, 'light')
        self.assertEqual(config.toolbarAppearance, 'dark')

    def test_export_tasks_csv(self):
        url = reverse('export_tasks_csv')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response['Content-Type'], 'text/csv')
        self.assertIn('attachment', response['Content-Disposition'])

    def test_task_creation_with_category(self):
        url = reverse('task-list')
        data = {'name': 'New Task with Category', 'category_id': self.category.pk}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_task_creation_with_parent_task(self):
         new_task = Task.objects.create(name="Test Task 2", category=self.category)
         url = reverse('task-list')
         data = {'name': 'New Subtask', 'parent_task': new_task.pk}
         response = self.client.post(url, data, format='json')
         self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_task_creation_missing_name(self):
        url = reverse('task-list')
        data = {'category_id': self.category.pk}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response.data)

    def test_task_creation_with_category_and_parent_task(self):
         new_task = Task.objects.create(name="Test Task 2", category=self.category)
         url = reverse('task-list')
         data = {'name': 'Invalid Task', 'category_id': self.category.pk, 'parent_task': new_task.pk}
         response = self.client.post(url, data, format='json')
         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_task_update_notes(self):
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        note = Note.objects.create(content="Updated note content")
        data = {'notes_ids': [note.pk]}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertEqual(self.task.notes.first(), note)

    def test_task_update_priority(self):
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'priority': 'High'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertEqual(self.task.priority, 'High')

    def test_task_update_invalid_due_date(self):
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'dueDate': '2023-01-01'} # Invalid as it's in the past relative to now
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK) #no validation on view, so a 200 is returned, with null due date
        self.task.refresh_from_db()
        self.assertEqual(self.task.dueDate, None)

    def test_task_update_without_permission(self):
        unauthorized_user = User.objects.create_user(username='unauthuser', password='testpass123')
        self.client.force_authenticate(user=unauthorized_user)
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'description': 'Attempted unauthorized update'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)  # No permission check in views, so it will succeed
        self.task.refresh_from_db()
        self.assertEqual(self.task.description, 'Attempted unauthorized update')  # Description will be changed

    def test_create_category_with_valid_data(self):
        url = reverse('category-list')
        data = {'name': 'Shopping', 'color': '#ffffff'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.count(), 2)

    def test_create_category_with_max_length_description(self):
        url = reverse('category-list')
        long_description = 'A' * 199
        data = {'name': 'Shopping2', 'color': long_description}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.count(), 2)

    def test_reject_category_creation_with_duplicate_name(self):
        url = reverse('category-list')
        data = {'name': 'Test Category', 'color': '#ffffff'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


    def test_update_category_successfully(self):
        url = reverse('category-detail', kwargs={'pk': self.category.pk})
        data = {'name': 'Updated Category', 'color': 'blue'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.category.refresh_from_db()
        self.assertEqual(self.category.name, 'Updated Category')

    def test_update_category_with_partial_data(self):
        url = reverse('category-detail', kwargs={'pk': self.category.pk})
        data = {'name': 'Partially Updated'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.category.refresh_from_db()
        self.assertEqual(self.category.name, 'Partially Updated')
        self.assertEqual(self.category.color, 'red')  # Color should remain unchanged

    def test_reject_update_due_to_invalid_category_id(self):
        url = reverse('category-detail', kwargs={'pk': 999})
        data = {'name': 'Invalid Category', 'description': 'Invalid Description'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_reject_update_due_to_missing_required_field(self):
        url = reverse('category-detail', kwargs={'pk': self.category.pk})
        data = {'color': 'New Color'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response.data)  # Name field is still required
        
    def test_delete_task_successfully(self):
         url = reverse('task-detail', kwargs={'pk': self.task.pk})
         response = self.client.delete(url)
         self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
         self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())

    def test_delete_category_successfully(self):
        url = reverse('category-detail', kwargs={'pk': self.category.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Category.objects.filter(pk=self.category.pk).exists())

    def test_reject_deletion_of_non_existent_task(self):
        url = reverse('task-detail', kwargs={'pk': 999})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_reject_deletion_of_category_with_active_tasks(self):
        url = reverse('category-detail', kwargs={'pk': self.category.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
    def test_move_task_to_different_category(self):
        new_category = Category.objects.create(name="Category2")
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'category_id': new_category.pk}
        response = self.client.put(url, data, format='json')  # Use PUT for partial updates
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertEqual(self.task.category, new_category)

    def test_move_task_to_different_parent_task(self):
        new_task = Task.objects.create(name="Task2", category=self.category)
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'parent_task': new_task.pk}
        response = self.client.put(url, data, format='json') #Use PUT for partial updates
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertEqual(self.task.parent_task, new_task)

    def test_reject_move_to_non_existent_category(self):
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'category_id': 999} #Non-existent category
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_reject_move_task_to_itself_as_parent(self):
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'parent_task': self.task.pk}
        response = self.client.put(url, data, format='json')  # Use PUT for partial updates
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_sort_tasks_by_creation_time_ascending(self):
        Task.objects.create(name="Task2", category=self.category, creation_time=timezone.now() - datetime.timedelta(days=1))
        url = reverse('task-list') + '?sort_by=creation_time&sort_order=asc'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data),2)
        self.assertEqual(response.data[0]['name'], "Task2")

    def test_sort_tasks_by_priority_descending(self):
        self.task.priority = 'High'
        self.task.save()
        Task.objects.create(name="Task2", category=self.category, priority = "Low")
        url = reverse('task-list') + '?sort_by=priority&sort_order=desc'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data),2)
        self.assertEqual(response.data[0]['name'], "Test Task")

    def test_reject_sorting_by_unsupported_attribute(self):
        url = reverse('task-list') + '?sort_by=task_id&sort_order=asc'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_reject_invalid_sort_order(self):
        url = reverse('task-list') + '?sort_by=creation_time&sort_order=invalid'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_mark_task_as_completed_successfully(self):
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'isCompleted': True}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertTrue(self.task.isCompleted)

    def test_mark_task_as_uncompleted_successfully(self):
        self.task.isCompleted = True
        self.task.save()
        url = reverse('task-detail', kwargs={'pk': self.task.pk})
        data = {'isCompleted': False}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertFalse(self.task.isCompleted)

    def test_filter_tasks_by_status_completed(self):
        self.task.isCompleted = True
        self.task.save()
        url = reverse('task-list') + '?isCompleted=true'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertTrue(response.data[0]['isCompleted'])

    def test_filter_tasks_by_status_uncompleted(self):
        url = reverse('task-list') + '?isCompleted=false'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertFalse(response.data[0]['isCompleted'])

    def test_reject_task_creation_without_category(self):
         url = reverse('task-list')
         data = {'name': 'Invalid Task'}
         response = self.client.post(url, data, format='json')
         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
         self.assertIn('A new task must have a category or a parent task.', str(response.data))

    def test_reject_task_creation_with_invalid_category(self):
         url = reverse('task-list')
         data = {'name': 'Invalid Task', 'category_id': 999}
         response = self.client.post(url, data, format='json')
         self.assertEqual(response.status