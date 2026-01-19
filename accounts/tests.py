from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse


class AccountsTests(TestCase):
    """Тесты для раздела аккаунтов (регистрация, вход, профиль)"""

    def setUp(self):
        """Подготовка тестовых данных перед каждым тестом"""
        self.User = get_user_model()
        self.client = Client()

        # URL-адреса для тестирования
        self.register_url = reverse("register")
        self.login_url = reverse("login")
        self.profile_url = reverse("profile")

        # Данные для регистрации нового пользователя
        self.user_data = {
            "username": "testuser",
            "email": "test@example.com",
            "password1": "TestPass123",
            "password2": "TestPass123",
            "first_name": "Test",
            "last_name": "User",
            "phone_number": "+7 (999) 123-45-67",
        }

        # Создание существующего пользователя для тестов входа
        self.existing_user = self.User.objects.create_user(
            username="existinguser",
            email="existing@example.com",
            password="ExistingPass123",
            first_name="Existing",
            last_name="User",
            phone_number="+7 (999) 999-99-99",
        )

    def test_register_page_loads(self):
        """Тест загрузки страницы регистрации"""
        response = self.client.get(self.register_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Регистрация")
        self.assertTemplateUsed(response, "accounts/register_simple.html")

    def test_user_registration_success(self):
        """Тест успешной регистрации пользователя"""
        response = self.client.post(self.register_url, self.user_data)

        # Проверка редиректа после успешной регистрации
        self.assertEqual(response.status_code, 302)

        # Проверка создания пользователя в БД
        user = self.User.objects.get(username="testuser")
        self.assertEqual(user.email, "test@example.com")
        self.assertEqual(user.first_name, "Test")
        self.assertEqual(user.last_name, "User")
        self.assertEqual(user.phone_number, "+7 (999) 123-45-67")

    def test_user_registration_invalid_phone(self):
        """Тест регистрации с неверным номером телефона"""
        invalid_data = self.user_data.copy()
        invalid_data["phone_number"] = "invalid-phone"

        response = self.client.post(self.register_url, invalid_data)

        # Пользователь не должен быть создан
        self.assertFalse(self.User.objects.filter(username="testuser").exists())

        # Страница должна отображать форму с ошибкой
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Регистрация")

    def test_user_registration_password_mismatch(self):
        """Тест регистрации с несовпадающими паролями"""
        invalid_data = self.user_data.copy()
        invalid_data["password2"] = "DifferentPass123"

        response = self.client.post(self.register_url, invalid_data)

        # Пользователь не должен быть создан
        self.assertFalse(self.User.objects.filter(username="testuser").exists())

        # Страница должна отображать форму с ошибкой
        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):
        """Тест загрузки страницы входа"""
        response = self.client.get(self.login_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Вход в личный кабинет")
        self.assertTemplateUsed(response, "accounts/login.html")

    def test_user_login_success(self):
        """Тест успешного входа пользователя"""
        login_data = {
            "username": "existinguser",
            "password": "ExistingPass123",
        }

        response = self.client.post(self.login_url, login_data, follow=True)

        # Проверка аутентификации
        self.assertTrue(response.context["user"].is_authenticated)

        # Проверка редиректа на страницу профиля
        self.assertRedirects(response, reverse("profile"))

    def test_user_login_invalid_credentials(self):
        """Тест входа с неверными учетными данными"""
        login_data = {
            "username": "existinguser",
            "password": "WrongPass123",
        }

        response = self.client.post(self.login_url, login_data)

        # Пользователь не должен быть аутентифицирован
        self.assertFalse(response.context["user"].is_authenticated)

    def test_profile_page_requires_login(self):
        """Тест, что страница профиля требует аутентификации"""
        response = self.client.get(self.profile_url)

        # Проверка редиректа на страницу входа
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith("/accounts/login/"))

    def test_profile_page_authenticated(self):
        """Тест доступа к странице профиля аутентифицированным пользователем"""
        self.client.login(username="existinguser", password="ExistingPass123")

        response = self.client.get(self.profile_url)

        # Проверка успешного доступа
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Личный кабинет")
        self.assertTemplateUsed(response, "accounts/profile.html")

    def test_patient_profile_creation(self):
        """Тест создания медицинского профиля"""
        self.client.login(username="existinguser", password="ExistingPass123")

        profile_data = {
            "blood_type": "A+",
            "allergies": "Пыльца, арахис",
            "chronic_diseases": "Астма",
            "emergency_contact_name": "Иван Иванов",
            "emergency_contact_phone": "+7 (999) 999-99-99",
            "notes": "Тестовые заметки",
        }

        response = self.client.post(reverse("patient_profile_edit"), profile_data)

        # Проверка редиректа после сохранения
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("profile"))

        # Проверка создания профиля
        user = self.User.objects.get(username="existinguser")
        self.assertTrue(hasattr(user, "patient_profile"))
        self.assertEqual(user.patient_profile.blood_type, "A+")
        self.assertEqual(user.patient_profile.allergies, "Пыльца, арахис")


class CustomUserModelTest(TestCase):
    """Тесты для кастомной модели пользователя"""

    def setUp(self):
        """Инициализация перед тестами модели"""
        self.User = get_user_model()

    def test_create_user(self):
        """Тест создания обычного пользователя"""
        user = self.User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="testpass123",
            phone_number="+7 (999) 123-45-67",
        )

        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.email, "test@example.com")
        self.assertTrue(user.check_password("testpass123"))
        self.assertEqual(user.phone_number, "+7 (999) 123-45-67")
        self.assertFalse(user.is_staff)
