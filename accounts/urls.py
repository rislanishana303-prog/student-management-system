from django.contrib.auth import views as auth_views
from django.urls import path

from . import views
from .forms import ChangePasswordForm, LoginForm, ResetConfirmForm, ResetRequestForm

FORM_PAGE = 'accounts/auth_form.html'
MESSAGE_PAGE = 'accounts/auth_message.html'

urlpatterns = [
    path('signup/', views.signup, name='signup'),

    path('login/', auth_views.LoginView.as_view(
        template_name=FORM_PAGE,
        authentication_form=LoginForm,
        redirect_authenticated_user=True,
        extra_context={'title': 'Log in', 'button': 'Log in'}), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('password-change/', auth_views.PasswordChangeView.as_view(
        template_name=FORM_PAGE,
        form_class=ChangePasswordForm,
        extra_context={'title': 'Change password', 'button': 'Change password'}),
        name='password_change'),
    path('password-change/done/', auth_views.PasswordChangeDoneView.as_view(
        template_name=MESSAGE_PAGE,
        extra_context={'title': 'Password changed',
                       'text': 'Your password was updated successfully.',
                       'link_name': 'student_list', 'link_text': 'Back to students'}),
        name='password_change_done'),

    path('password-reset/', auth_views.PasswordResetView.as_view(
        template_name=FORM_PAGE,
        form_class=ResetRequestForm,
        email_template_name='accounts/password_reset_email.txt',
        subject_template_name='accounts/password_reset_subject.txt',
        extra_context={'title': 'Forgot your password?', 'button': 'Send reset link'}),
        name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(
        template_name=MESSAGE_PAGE,
        extra_context={'title': 'Check your email',
                       'text': 'If an account exists for that email, a reset link has been sent.',
                       'link_name': 'login', 'link_text': 'Back to log in'}),
        name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='accounts/password_reset_confirm.html',
        form_class=ResetConfirmForm),
        name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(
        template_name=MESSAGE_PAGE,
        extra_context={'title': 'Password updated',
                       'text': 'Your password was changed. You can log in now.',
                       'link_name': 'login', 'link_text': 'Log in'}),
        name='password_reset_complete'),
]