from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, UpdateView
from django.urls import reverse_lazy
from django.contrib import messages
from .forms import CustomUserCreationForm, PatientProfileForm, CustomUserChangeForm
from .models import CustomUser, PatientProfile
from appointments.models import Appointment


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                # Сохраняем пользователя
                user = form.save()

                # Логиним пользователя
                login(request, user)

                messages.success(request, 'Регистрация прошла успешно! Добро пожаловать!')
                return redirect('profile')

            except Exception as e:
                messages.error(request, f'Ошибка при регистрации: {str(e)}')
                # Для отладки
                print(f"Ошибка при сохранении пользователя: {e}")
        else:
            # Отображаем ошибки формы
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
            # Для отладки
            print("Ошибки формы:", form.errors)
    else:
        form = CustomUserCreationForm()

    # Используем упрощенный шаблон
    return render(request, 'accounts/register_simple.html', {'form': form})


class ProfileView(LoginRequiredMixin, DetailView):
    model = CustomUser
    template_name = 'accounts/profile.html'
    context_object_name = 'user_profile'

    def get_object(self):
        return self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['appointments'] = Appointment.objects.filter(
            patient=self.request.user
        ).order_by('-date_time')[:10]
        return context


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = CustomUser
    form_class = CustomUserChangeForm
    template_name = 'accounts/profile_edit.html'
    success_url = reverse_lazy('profile')

    def get_object(self):
        return self.request.user


@login_required
def update_patient_profile(request):
    profile, created = PatientProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = PatientProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Медицинская информация обновлена!')
            return redirect('profile')
    else:
        form = PatientProfileForm(instance=profile)

    return render(request, 'accounts/patient_profile_edit.html', {'form': form})

@login_required
def custom_logout(request):
    """Кастомное представление для выхода из системы"""
    logout(request)
    messages.success(request, 'Вы успешно вышли из системы.')
    return redirect('home')
