from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Category, Ticket


class TicketAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = get_user_model().objects.create_user(username='test_owner')
        cls.other = get_user_model().objects.create_user(username='test_other')
        cls.category = Category.objects.create(name='Network')
        cls.ticket = Ticket.objects.create(title='Wi-Fi issue', description='Slow connection', category=cls.category, reporter=cls.owner, priority='High')

    def test_anonymous_redirect(self):
        for name, args in [('ticket_list', []), ('ticket_create', []), ('ticket_detail', [self.ticket.pk]), ('ticket_update', [self.ticket.pk])]:
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name, args=args)).status_code, 302)

    def test_list_and_detail(self):
        self.client.force_login(self.other)
        self.assertContains(self.client.get(reverse('ticket_list')), self.ticket.title)
        response = self.client.get(self.ticket.get_absolute_url())
        self.assertContains(response, self.ticket.description)
        self.assertNotContains(response, reverse('ticket_update', args=[self.ticket.pk]))

    def test_empty_list(self):
        Ticket.objects.all().delete()
        self.client.force_login(self.owner)
        self.assertContains(self.client.get(reverse('ticket_list')), 'No tickets yet.')

    def test_title_validation_and_create(self):
        self.client.force_login(self.other)
        url = reverse('ticket_create')
        data = {'title': 'ABC', 'description': 'A problem', 'priority': 'Medium', 'category': self.category.pk}
        self.assertContains(self.client.post(url, data), 'Title must be at least 5 characters long.')
        data['title'] = 'Another issue'
        response = self.client.post(url, data)
        ticket = Ticket.objects.get(title=data['title'])
        self.assertEqual(ticket.reporter, self.other)
        self.assertRedirects(response, ticket.get_absolute_url())

    def test_reporter_only_edit(self):
        url = reverse('ticket_update', args=[self.ticket.pk])
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(url).status_code, 403)
        self.assertEqual(self.client.post(url, {'title': 'Unauthorized edit'}).status_code, 403)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertContains(self.client.get(self.ticket.get_absolute_url()), url)
        data = {'title': 'Updated issue', 'description': 'Updated description', 'priority': 'Low', 'category': self.category.pk}
        self.assertRedirects(self.client.post(url, data), self.ticket.get_absolute_url())
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.title, 'Updated issue')
        self.assertEqual(self.ticket.reporter, self.owner)

    def test_logout(self):
        self.client.force_login(self.owner)
        self.assertRedirects(self.client.post(reverse('logout')), reverse('login'))
        self.assertEqual(self.client.get(reverse('ticket_list')).status_code, 302)
