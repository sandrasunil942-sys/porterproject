from django.shortcuts import render


def home(request):
    services = [
        {"name": "Mini Truck", "image_url": "/static/images/mini_truck.png"},
        {"name": "Bike Delivery", "image_url": "/static/images/bike.png"},
    ]

    faqs = [
        {"question": "What is Porter App?", "answer": "Porter is a logistics platform for intracity and intercity goods movement."},
        {"question": "How do I use Porter App?", "answer": "Download the app, choose your service, and book a vehicle instantly."},
        {"question": "How do I book a tempo/mini truck/bike or intercity courier services online from the Porter app?", "answer": "Simply select pickup and drop locations, choose vehicle, and confirm booking."},
        {"question": "Does Porter transport between cities?", "answer": "Yes, Porter provides intercity logistics and courier services."},
        {"question": "What are the items that are prohibited by Porter?", "answer": "Illegal items, perishable goods, explosives, and restricted government-regulated goods."},
    ]

    return render(request, "home.html", {"services": services, "faqs": faqs})
