from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordChangeForm,
    PasswordResetForm,
    SetPasswordForm,
    UserCreationForm,
)
from django.contrib.auth.models import User


class BootstrapMixin:
    """Every field gets Bootstrap classes; fields with errors turn red."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

    def full_clean(self):
        super().full_clean()
        for name in (self._errors or {}):
            if name in self.fields:
                widget = self.fields[name].widget
                widget.attrs['class'] = widget.attrs.get('class', '') + ' is-invalid'


class SignupForm(BootstrapMixin, UserCreationForm):
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField()

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email


class LoginForm(BootstrapMixin, AuthenticationForm):
    pass


class ChangePasswordForm(BootstrapMixin, PasswordChangeForm):
    pass


class ResetRequestForm(BootstrapMixin, PasswordResetForm):
    pass


class ResetConfirmForm(BootstrapMixin, SetPasswordForm):
    pass