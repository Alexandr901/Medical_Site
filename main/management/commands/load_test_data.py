from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from accounts.models import PatientProfile
from appointments.models import Appointment
from contacts.models import Branch, ContactMessage
from main.models import Doctor, HomePageContent, SiteSetting
from services.models import Service, ServiceCategory

User = get_user_model()


class Command(BaseCommand):
    help = "Загружает тестовые данные в базу данных"

    def handle(self, *args, **kwargs):
        # Создаем суперпользователя
        if not User.objects.filter(username="admin").exists():
            admin_user = User.objects.create_superuser(
                username="admin",
                email="admin@medical.ru",
                password="admin123",
                first_name="Администратор",
                last_name="Системы",
                phone_number="+7 (999) 999-99-99",
            )
            self.stdout.write(self.style.SUCCESS("✅ Суперпользователь создан"))
        else:
            admin_user = User.objects.get(username="admin")

        # Создаем тестового пользователя
        if not User.objects.filter(username="testuser").exists():
            test_user = User.objects.create_user(
                username="testuser",
                email="test@medical.ru",
                password="test123",
                first_name="Иван",
                last_name="Иванов",
                phone_number="+7 (999) 123-45-67",
            )
            self.stdout.write(self.style.SUCCESS("✅ Тестовый пользователь создан"))
        else:
            test_user = User.objects.get(username="testuser")

        # Настройки сайта
        if not SiteSetting.objects.exists():
            SiteSetting.objects.create(
                site_name='Медицинский Диагностический Центр "Здоровье"',
                site_description="Современная диагностика на оборудовании экспертного класса",
                phone_number="+7 (495) 123-45-67",
                email="info@meddiagnostic.ru",
                address="г. Москва, ул. Медицинская, д. 15, этаж 3",
                working_hours="Пн-Пт: 8:00-20:00\nСб: 9:00-18:00\nВс: 10:00-16:00",
                facebook_url="https://facebook.com/meddiagnostic",
                instagram_url="https://instagram.com/meddiagnostic",
            )
            self.stdout.write(self.style.SUCCESS("✅ Настройки сайта созданы"))

        # Главная страница
        if not HomePageContent.objects.exists():
            HomePageContent.objects.create(
                title="Профессиональная медицинская диагностика",
                subtitle="Точность, надежность, современные технологии для вашего здоровья",
                about_title="О нашем диагностическом центре",
                about_content="Мы предоставляем полный спектр диагностических услуг с использованием современного оборудования и передовых технологий. Наша команда состоит из высококвалифицированных специалистов с многолетним опытом работы.",
                services_title="Наши диагностические услуги",
                services_description="От простых анализов до сложных исследований - мы предлагаем полный спектр медицинских услуг",
            )
            self.stdout.write(self.style.SUCCESS("✅ Контент главной страницы создан"))

        # Врачи
        if not Doctor.objects.exists():
            doctor1 = Doctor.objects.create(
                name="Иванов Петр Сергеевич",
                specialization="cardiologist",
                qualification="Доктор медицинских наук, профессор",
                experience=25,
                description="Ведущий кардиолог с 25-летним опытом работы. Специализируется на диагностике и лечении сердечно-сосудистых заболеваний.",
            )

            doctor2 = Doctor.objects.create(
                name="Сидорова Мария Ивановна",
                specialization="neurologist",
                qualification="Кандидат медицинских наук",
                experience=15,
                description="Специалист по нейродиагностике. Проводит комплексные обследования нервной системы.",
            )

            doctor3 = Doctor.objects.create(
                name="Петров Алексей Владимирович",
                specialization="radiologist",
                qualification="Врач высшей категории",
                experience=18,
                description="Специалист по лучевой диагностике. Владеет всеми современными методами визуализации.",
            )

            doctor4 = Doctor.objects.create(
                name="Кузнецова Елена Александровна",
                specialization="therapist",
                qualification="Врач первой категории",
                experience=12,
                description="Терапевт с опытом работы в диагностике широкого спектра заболеваний.",
            )

            self.stdout.write(self.style.SUCCESS("✅ Врачи созданы"))

        # Категории услуг
        if not ServiceCategory.objects.exists():
            cardiology = ServiceCategory.objects.create(
                name="Кардиология",
                description="Диагностика и лечение сердечно-сосудистых заболеваний",
                icon="fas fa-heart",
                order=1,
            )

            neurology = ServiceCategory.objects.create(
                name="Неврология",
                description="Исследование и лечение заболеваний нервной системы",
                icon="fas fa-brain",
                order=2,
            )

            radiology = ServiceCategory.objects.create(
                name="Радиология",
                description="Лучевая диагностика различных заболеваний",
                icon="fas fa-x-ray",
                order=3,
            )

            laboratory = ServiceCategory.objects.create(
                name="Лабораторные исследования",
                description="Анализы крови, мочи и других биологических материалов",
                icon="fas fa-flask",
                order=4,
            )

            self.stdout.write(self.style.SUCCESS("✅ Категории услуг созданы"))

        # Услуги
        if not Service.objects.exists():
            # Кардиология
            Service.objects.create(
                category=cardiology,
                name="ЭКГ (электрокардиография)",
                slug="ekg",
                description="Регистрация электрической активности сердца",
                full_description="Электрокардиография - метод регистрации электрической активности сердца. Позволяет оценить ритм сердца, выявить нарушения проводимости, диагностировать ишемическую болезнь сердца, инфаркт миокарда и другие патологии.",
                price=1500.00,
                duration=30,
                preparation="Не требуется специальной подготовки. Рекомендуется избегать физических нагрузок за 2 часа до исследования.",
                results_time="30 минут",
                is_active=True,
            )

            Service.objects.create(
                category=cardiology,
                name="Суточное мониторирование ЭКГ (Холтер)",
                slug="holter",
                description="24-часовое наблюдение за работой сердца",
                full_description="Суточное мониторирование ЭКГ по Холтеру позволяет оценить работу сердца в течение суток в условиях обычной активности пациента. Выявляет нарушения ритма и проводимости, которые могут не регистрироваться при стандартной ЭКГ.",
                price=3500.00,
                duration=1440,  # 24 часа
                preparation="Принять душ перед установкой прибора, так как во время исследования нельзя мочить аппарат.",
                results_time="1-2 рабочих дня",
                is_active=True,
            )

            # Неврология
            Service.objects.create(
                category=neurology,
                name="ЭЭГ (электроэнцефалография)",
                slug="eeg",
                description="Исследование электрической активности мозга",
                full_description="Электроэнцефалография - метод исследования функционального состояния головного мозга. Позволяет диагностировать эпилепсию, нарушения сна, опухоли мозга, последствия черепно-мозговых травм и другие патологии.",
                price=2500.00,
                duration=60,
                preparation="Вымыть голову накануне исследования, не использовать средства для укладки волос. Не принимать успокоительные препараты за 24 часа до исследования.",
                results_time="1-2 рабочих дня",
                is_active=True,
            )

            # Радиология
            Service.objects.create(
                category=radiology,
                name="КТ головного мозга",
                slug="kt-brain",
                description="Компьютерная томография головного мозга",
                full_description="Компьютерная томография головного мозга - современный метод диагностики, позволяющий получить послойные изображения структур мозга. Выявляет опухоли, кровоизлияния, травматические повреждения, аномалии развития.",
                price=4500.00,
                duration=30,
                preparation="Снять все металлические украшения. При контрастном исследовании - не есть за 4 часа до процедуры.",
                results_time="1-2 рабочих дня",
                is_active=True,
            )

            # Лабораторные исследования
            Service.objects.create(
                category=laboratory,
                name="Общий анализ крови",
                slug="blood-test",
                description="Комплексная оценка состояния здоровья",
                full_description="Общий анализ крови включает определение количества эритроцитов, лейкоцитов, тромбоцитов, уровня гемоглобина, гематокрита, лейкоцитарной формулы и СОЭ. Позволяет выявить анемии, воспалительные процессы, инфекции, нарушения свертываемости крови.",
                price=800.00,
                duration=15,
                preparation="Сдавать натощак (не менее 8 часов голода). Можно пить воду. Избегать физических нагрузок накануне.",
                results_time="1 рабочий день",
                is_active=True,
            )

            self.stdout.write(self.style.SUCCESS("✅ Услуги созданы"))

        # Филиалы
        if not Branch.objects.exists():
            Branch.objects.create(
                name="Центральный филиал",
                address="г. Москва, ул. Медицинская, д. 15",
                phone="+7 (495) 123-45-67",
                email="central@meddiagnostic.ru",
                latitude=55.7558,
                longitude=37.6173,
                working_hours="Пн-Пт: 8:00-20:00\nСб: 9:00-18:00\nВс: 10:00-16:00",
                is_main=True,
            )

            Branch.objects.create(
                name="Северный филиал",
                address="г. Москва, пр-т Мира, д. 120",
                phone="+7 (495) 234-56-78",
                email="north@meddiagnostic.ru",
                latitude=55.8191,
                longitude=37.6220,
                working_hours="Пн-Пт: 9:00-19:00\nСб: 10:00-17:00\nВс: выходной",
                is_main=False,
            )

            self.stdout.write(self.style.SUCCESS("✅ Филиалы созданы"))

        # Тестовые записи на прием
        if not Appointment.objects.exists():
            from datetime import timedelta

            from django.utils import timezone

            # Получаем услуги и врачей
            service1 = Service.objects.get(slug="ekg")
            service2 = Service.objects.get(slug="eeg")
            doctor1 = Doctor.objects.first()
            doctor2 = Doctor.objects.last()

            # Создаем записи на разные даты
            Appointment.objects.create(
                patient=test_user,
                service=service1,
                doctor=doctor1,
                date_time=timezone.now() + timedelta(days=1),
                status="confirmed",
                symptoms="Периодические боли в груди, одышка при физической нагрузке",
            )

            Appointment.objects.create(
                patient=test_user,
                service=service2,
                doctor=doctor2,
                date_time=timezone.now() + timedelta(days=3),
                status="pending",
                symptoms="Головные боли, головокружение, ухудшение памяти",
            )

            Appointment.objects.create(
                patient=test_user,
                service=service1,
                date_time=timezone.now() - timedelta(days=5),
                status="completed",
                symptoms="Профилактический осмотр",
            )

            self.stdout.write(self.style.SUCCESS("✅ Тестовые записи на прием созданы"))

        # Медицинский профиль для тестового пользователя
        if not PatientProfile.objects.filter(user=test_user).exists():
            PatientProfile.objects.create(
                user=test_user,
                blood_type="A+",
                allergies="Пыльца, пенициллин",
                chronic_diseases="Гипертоническая болезнь I степени",
                emergency_contact_name="Иванова Мария Петровна",
                emergency_contact_phone="+7 (999) 987-65-43",
                notes="Пациент наблюдается с 2020 года. Регулярно проходит профилактические осмотры.",
            )
            self.stdout.write(self.style.SUCCESS("✅ Медицинский профиль создан"))

        # Тестовые сообщения обратной связи
        if not ContactMessage.objects.exists():
            ContactMessage.objects.create(
                name="Сергей Петров",
                email="sergey@example.com",
                phone="+7 (999) 111-22-33",
                subject="Запись на прием",
                message="Здравствуйте! Хотел бы записаться на прием к кардиологу на следующей неделе.",
                status="answered",
            )

            ContactMessage.objects.create(
                name="Анна Сидорова",
                email="anna@example.com",
                phone="+7 (999) 222-33-44",
                subject="Вопрос о услугах",
                message="Подскажите, пожалуйста, делаете ли вы МРТ суставов?",
                status="read",
            )

            self.stdout.write(self.style.SUCCESS("✅ Тестовые сообщения созданы"))

        self.stdout.write(
            self.style.SUCCESS("\n🎉 Все тестовые данные успешно загружены!")
        )
        self.stdout.write(self.style.SUCCESS("\nДоступные учетные записи:"))
        self.stdout.write(
            self.style.SUCCESS("👨‍💼 Администратор: логин - admin, пароль - admin123")
        )
        self.stdout.write(
            self.style.SUCCESS("👤 Пользователь: логин - testuser, пароль - test123")
        )
