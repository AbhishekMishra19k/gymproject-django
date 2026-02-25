from django.shortcuts import render

def home(request):
    context = {
        'gym_name': 'Golden Gym',
        'tagline': 'Build Your Dream Body',
    }
    return render(request, 'goldenapp/home.html', context)


def feature(request):
    context = {
        'features': [
            'Modern Equipment',
            'Certified Trainers',
            'Personal Training',
            'Diet & Nutrition Plan'
        ]
    }
    return render(request, 'goldenapp/feature.html', context)

def header(request):
    return render(request, 'goldenapp/header.html')
def footer(request):
    return render(request, 'goldenapp/footer.html')
def membership(request):
    context = {
        'plans': [
            {'name': 'Basic', 'price': '₹999'},
            {'name': 'Silver', 'price': '₹1499'},
            {'name': 'Gold', 'price': '₹1999'},
            {'name': 'Platinum', 'price': '₹2499'},
            {'name': 'Premium', 'price': '₹2999'}
        ]
    }
    return render(request, 'goldenapp/membership.html', context)


def testimonial(request):
    context = {
        'reviews': [
            'Best Gym in City!',
            'Very Professional Trainers!',
            'Amazing Environment!'
        ]
    }
    return render(request, 'goldenapp/testimonial.html', context)


def contact(request):
    context = {
        'phone': '+91 9876543210',
        'email': 'goldengym@gmail.com',
        'address': 'Banda, MP'
    }
    return render(request, 'goldenapp/contact.html', context)
