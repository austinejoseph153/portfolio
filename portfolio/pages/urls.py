from django.urls import path
from .views import HomeTemplateView, contact_view

app_name = "pages"
urlpatterns = [
    path("", view=HomeTemplateView.as_view(), name="home"),
    path("contact/", view=contact_view, name="contact")
]