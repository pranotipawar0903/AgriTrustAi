from django.shortcuts import render
from .models import Product,Rating
from django.shortcuts import render, redirect, get_object_or_404
import random
import uuid


from .ai import get_ai_response
def home(request):
    return render(request, "index.html")


def select_role(request):
    return render(request, "select_role.html")

def farmer_dashboard(request):
    return render(request, "farmer_dashboard.html")

def retailer_dashboard(request):
    return render(request, "retailer_dashboard.html")

def customer_dashboard(request):
    return render(request, "customer_dashboard.html")

def agri(request):
    return render(request, "agri.html")

def machine(request):
    return render(request, "machine.html")

def fertilizer(request):
    return render(request, "fertilizer.html")

def about(request):
    return render(request, "about.html")

def contact(request):
    return render(request, "contact.html")






def dashboard_redirect(request):
    return render(request, "index.html")
from .ai import get_ai_response





def dashboard_redirect(request):
    return render(request, "index.html")


def generate_batch(name):
    code = name[:3].upper()
    num = random.randint(100, 999)
    return f"{code}-2026-{num}"



def farmer_dashboard(request):

    if request.method == "POST":

       
        batch_id = str(uuid.uuid4())[:8]

        Product.objects.create(
            name=request.POST.get("name"),
            category=request.POST.get("category"),
            quantity=request.POST.get("quantity"),
            unit=request.POST.get("unit"),
            harvest_date=request.POST.get("harvest_date"),
            status=request.POST.get("status"),
            farmer_image=request.FILES.get("farmer_image"),
            batch=batch_id  
        )

        return redirect("farmer_dashboard")

    products = Product.objects.all()

    return render(request, "farmer_dashboard.html", {
        "products": products
    })

def retailer_dashboard(request):
    products = Product.objects.all()
    return render(request, "retailer_dashboard.html", {
        "products": products
    })


def customer_dashboard(request):
    products = Product.objects.filter(is_verified=True)
    return render(request, "customer_dashboard.html", {
        "products": products
    })


def ai_page(request):
    response = ""

    if request.method == "POST":
        user_input = request.POST.get("user_input")
        response = get_ai_response(user_input)

    return render(request, "ai.html", {"response": response})

def farmer_login(request):
    return render(request, "farmer_login.html")
def verify_product(request):
    if request.method == "POST":
        batch = request.POST.get("batch")
        product = get_object_or_404(Product, batch=batch)

        product.is_verified = True
        product.safety_score = random.randint(80, 100)
        product.save()

    return redirect("retailer_dashboard")
def upload_lab_report(request, id):
    if request.method == "POST":
        product = get_object_or_404(Product, id=id)
        product.lab_report = request.FILES["lab_report"]
        product.save()

    return redirect("retailer_dashboard")
from django.shortcuts import render, redirect

def retailer_login(request):
    if request.method == "POST":
       
        return redirect("retailer_dashboard")

    return render(request, "retailer_login.html")


def submit_rating(request):
    if request.method == "POST":
        product_id = request.POST.get("product_id")
        customer_name = request.POST.get("customer_name")
        rating_value = request.POST.get("rating")
        comment = request.POST.get("comment")

        product = Product.objects.get(id=product_id)

        Rating.objects.create(
            product=product,
            customer_name=customer_name,
            rating=rating_value,
            comment=comment
        )

    return redirect("customer_dashboard")  

def product_detail(request, batch):
    product = get_object_or_404(Product, batch=batch)
    ratings = Rating.objects.filter(product=product)

    return render(request, "product_detail.html", {
        "product": product,
        "ratings": ratings
    })
    