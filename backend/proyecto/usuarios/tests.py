from django.test import TestCase
from .models import UsuarioPersonalizado
from .serializers import PerfilUsuarioSerializer, RegistroUsuarioSerializer


class UniqueUserEmailTests(TestCase):
    def setUp(self):
        self.user = UsuarioPersonalizado.objects.create_user(
            username='existing-user',
            email='existing@example.com',
            password='test-password',
        )

    def test_registration_rejects_an_email_used_by_another_user(self):
        serializer = RegistroUsuarioSerializer(data={
            'username': 'new-user',
            'email': 'existing@example.com',
            'password': 'test-password',
        })

        self.assertFalse(serializer.is_valid())
        self.assertIn('email', serializer.errors)

    def test_profile_update_rejects_an_email_used_by_another_user(self):
        other_user = UsuarioPersonalizado.objects.create_user(
            username='other-user',
            email='other@example.com',
            password='test-password',
        )
        serializer = PerfilUsuarioSerializer(
            other_user,
            data={'email': 'existing@example.com'},
            partial=True,
        )

        self.assertFalse(serializer.is_valid())
        self.assertIn('email', serializer.errors)

    def test_multiple_users_can_leave_email_blank(self):
        users = []
        for username in ('no-email-user', 'another-no-email-user'):
            serializer = RegistroUsuarioSerializer(data={
                'username': username,
                'email': '',
                'password': 'test-password',
            })
            self.assertTrue(serializer.is_valid(), serializer.errors)
            users.append(serializer.save())

        self.assertIsNone(users[0].email)
        self.assertIsNone(users[1].email)
