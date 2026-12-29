from django.contrib import messages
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
