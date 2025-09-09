from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from .models import Product
from django import forms

def home(request):
    return render(request, 'index.html')

def homepage(request):
    return render(request, 'homepage.html')

def offers(request):
    return render(request, 'offers.html')

def faq(request):
    return render(request, 'faq.html')

def return_policy(request):
    return render(request, 'return_policy.html')

def contact_us(request):
    return render(request, 'contact_us.html')

def shop_products(request):
    products = Product.objects.all()
    return render(request, 'shop_products.html', {'products': products})

def cart(request):
    # For now, use a session-based cart to avoid login requirement
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    # Get products from cart
    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(id=product_id)
            item_total = product.price * quantity
            total += item_total
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'total': item_total
            })
        except Product.DoesNotExist:
            pass
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'cart.html', context)

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    # Get or create cart in session
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    
    messages.success(request, f'{product.name} added to cart!')
    return redirect('products')

def remove_from_cart(request, item_id):
    cart = request.session.get('cart', {})
    if str(item_id) in cart:
        del cart[str(item_id)]
        request.session['cart'] = cart
        messages.success(request, 'Item removed from cart!')
    return redirect('cart')

def shop_goal(request):
    """View for shopping by fitness goals."""
    return render(request, 'shop_goal.html')

def privacypolicy(request):
    """View for privacy policy page."""
    return render(request, 'privacypolicy.html')

def terms_conditions(request):
    """View for terms and conditions page."""
    return render(request, 'terms_conditions.html')

def protein_calculator(request):
    """View for protein calculator page."""
    if request.method == 'POST':
        # Get form data
        weight = float(request.POST.get('weight', 0))
        height = float(request.POST.get('height', 0))
        age = int(request.POST.get('age', 0))
        gender = request.POST.get('gender', 'male')
        activity_level = request.POST.get('activity_level', 'moderate')
        goal = request.POST.get('goal', 'maintenance')
        
        # Calculate BMR (Basal Metabolic Rate)
        if gender == 'male':
            bmr = 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
        else:
            bmr = 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)
        
        # Activity multipliers
        activity_multipliers = {
            'sedentary': 1.2,
            'light': 1.375,
            'moderate': 1.55,
            'active': 1.725,
            'very_active': 1.9
        }
        
        # Calculate TDEE (Total Daily Energy Expenditure)
        tdee = bmr * activity_multipliers.get(activity_level, 1.55)
        
        # Protein calculation based on goal
        protein_multipliers = {
            'weight_loss': 1.6,  # grams per kg
            'maintenance': 1.2,
            'muscle_gain': 2.0
        }
        
        protein_per_kg = protein_multipliers.get(goal, 1.2)
        daily_protein_grams = weight * protein_per_kg
        
        # Convert to calories (1g protein = 4 calories)
        protein_calories = daily_protein_grams * 4
        
        context = {
            'weight': weight,
            'height': height,
            'age': age,
            'gender': gender,
            'activity_level': activity_level,
            'goal': goal,
            'bmr': round(bmr, 2),
            'tdee': round(tdee, 2),
            'daily_protein_grams': round(daily_protein_grams, 2),
            'protein_calories': round(protein_calories, 2),
            'calculated': True
        }
    else:
        context = {'calculated': False}
    
    return render(request, 'protein_calculator.html', context)
