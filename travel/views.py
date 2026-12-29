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
        "image": "https://images.unsplash.com/photo-1537996194471-e657df975ab4?auto=format&fit=crop&w=1200&q=85",
    },
    {
        "name": "Santorini",
        "country": "Greece",
        "tag": "Coastal charm",
        "price": "$1,680",
        "nights": "5 nights",
        "rating": "4.8",
        "image": "https://images.unsplash.com/photo-1570077188670-e3a8d69ac5ff?auto=format&fit=crop&w=1200&q=85",
    },
    {
        "name": "Kyoto",
        "country": "Japan",
        "tag": "Culture & calm",
        "price": "$1,420",
        "nights": "6 nights",
        "rating": "4.9",
        "image": "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?auto=format&fit=crop&w=1200&q=85",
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
