from django import forms
from django.contrib.auth.models import User
from .models import Product, ProductImage
class RegisterForm(forms.ModelForm):
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Повторите пароль", widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ["username","email"]
        labels = {"username":"Логин","email":"Электронная почта"}
    def clean(self):
        data = super().clean()
        if data.get("password") != data.get("password2"): self.add_error("password2","Пароли не совпадают.")
        return data
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name","price","color","is_active"]
