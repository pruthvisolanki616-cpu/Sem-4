from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import redirect, render

from .models import Booking, Destination


DESTINATIONS = [
    {
        "name": "Bali",
        "country": "Indonesia",
        "tag": "Island escape",
        "price": "$1,240",
        "nights": "7 nights",
        "rating": "4.9",
        "image": "travel/images/bali.jpg",
    },
    {
        "name": "Santorini",
        "country": "Greece",
        "tag": "Coastal charm",
        "price": "$1,680",
        "nights": "5 nights",
        "rating": "4.8",
        "image": "travel/images/santorini.jpg",
    },
    {
        "name": "Kyoto",
        "country": "Japan",
        "tag": "Culture & calm",
        "price": "$1,420",
        "nights": "6 nights",
        "rating": "4.9",
        "image": "travel/images/kyoto.jpg",
    },
    {
        "name": "Maldives",
        "country": "Indian Ocean",
        "tag": "Luxury retreat",
        "price": "$2,180",
        "nights": "6 nights",
        "rating": "4.9",
        "image": "travel/images/maldives.jpg",
    },
    {
        "name": "Cappadocia",
        "country": "Turkiye",
        "tag": "Otherworldly",
        "price": "$980",
        "nights": "4 nights",
        "rating": "4.8",
        "image": "travel/images/cappadocia.jpg",
    },
    {
        "name": "Swiss Alps",
        "country": "Switzerland",
        "tag": "Mountain air",
        "price": "$1,760",
        "nights": "7 nights",
        "rating": "4.9",
        "image": "travel/images/switzerland.jpg",
    },
    {
        "name": "Paris",
        "country": "France",
        "tag": "Art & romance",
        "price": "$1,390",
        "nights": "5 nights",
        "rating": "4.7",
        "image": "travel/images/paris.jpg",
    },
    {
        "name": "Marrakech",
        "country": "Morocco",
        "tag": "Design & souks",
        "price": "$1,050",
        "nights": "5 nights",
        "rating": "4.8",
        "image": "travel/images/marrakech.jpg",
    },
    {
        "name": "Costa Rica",
        "country": "Central America",
        "tag": "Wild nature",
        "price": "$1,320",
        "nights": "8 nights",
        "rating": "4.9",
        "image": "travel/images/costa-rica.jpg",
    },
]


def home(request):
    destinations = Destination.objects.all()
    if not destinations.exists():
        destinations = DESTINATIONS
    return render(request, "travel/home.html", {"destinations": destinations})


def search(request):
    destination = request.GET.get("destination", "").strip()
    date = request.GET.get("date", "").strip()
    travelers = request.GET.get("travelers", "2")
    results = list(Destination.objects.filter(name__icontains=destination))
    if not results:
        results = [
            item for item in DESTINATIONS
            if not destination or destination.lower() in item["name"].lower()
            or destination.lower() in item["country"].lower()
        ]
    return render(request, "travel/search.html", {
        "results": results,
        "destination": destination,
        "date": date,
        "travelers": travelers,
    })


def booking(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        destination = request.POST.get("destination", "").strip()
        date = request.POST.get("date", "").strip()
        travelers = request.POST.get("travelers", "2")
        if name and email and destination:
            Booking.objects.create(
                name=name,
                email=email,
                destination=destination,
                date=date,
                travelers=travelers,
            )
            messages.success(request, "Your trip request has been sent!")
        else:
            messages.error(request, "Please complete all required fields.")
    return redirect("home")


def signin(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            login(request, form.get_user())
            return redirect(request.GET.get("next") or "home")
        messages.error(request, "Please check your username and password.")
    return render(request, "travel/signin.html", {"form": form})


def signup(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome to Roamly! Your account is ready.")
            return redirect("home")
    return render(request, "travel/signup.html", {"form": form})


def about(request):
    return render(request, "travel/about.html")


def destinations(request):
    items = list(Destination.objects.all())
    if not items:
        items = DESTINATIONS
    return render(request, "travel/destinations.html", {"destinations": items})


def destination_detail(request, name):
    try:
        destination = Destination.objects.get(name__iexact=name)
    except Destination.DoesNotExist:
        destination = next(
            (item for item in DESTINATIONS if item["name"].lower() == name.lower()),
            None,
        )
    if destination is None:
        return redirect("destinations")
    return render(request, "travel/destination_detail.html", {"destination": destination})


def experiences(request):
    experiences = [
        {"title": "Island rhythms", "eyebrow": "Slow travel", "image": "travel/images/bali.jpg", "copy": "Wake beside the ocean, share tables with locals, and let each day unfold naturally."},
        {"title": "Aegean light", "eyebrow": "Coastal escape", "image": "travel/images/santorini.jpg", "copy": "Whitewashed lanes, quiet coves, and golden evenings along the Mediterranean."},
        {"title": "Sacred Japan", "eyebrow": "Culture & craft", "image": "travel/images/kyoto.jpg", "copy": "Ancient temples, seasonal cuisine, and thoughtful rituals beyond the guidebook."},
    ]
    return render(request, "travel/experiences.html", {"experiences": experiences})


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        if name and email and message:
            messages.success(request, "Thank you. Our travel team will be in touch shortly.")
            return redirect("contact")
        messages.error(request, "Please complete your name, email, and message.")
    return render(request, "travel/contact.html")
