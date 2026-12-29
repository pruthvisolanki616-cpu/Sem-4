from django.contrib.auth.views import LogoutView
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("search/", views.search, name="search"),
    path("booking/", views.booking, name="booking"),
    path("about/", views.about, name="about"),
    path("destinations/", views.destinations, name="destinations"),
    path("destinations/<str:name>/", views.destination_detail, name="destination_detail"),
    path("experiences/", views.experiences, name="experiences"),
    path("contact/", views.contact, name="contact"),
    path("signin/", views.signin, name="signin"),
    path("login/", views.signin, name="login"),
    path("signup/", views.signup, name="signup"),
    path("logout/", LogoutView.as_view(next_page="home"), name="logout"),
]
