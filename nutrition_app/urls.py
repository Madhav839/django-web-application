from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from products.views import homepage, return_policy, contact_us, shop_products, cart, add_to_cart, remove_from_cart, privacypolicy, terms_conditions, protein_calculator  # Import all views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('products.urls')),  # API endpoints
    path('', homepage, name='homepage'),  # Serve homepage at root
    path('return_policy/', return_policy, name='return_policy'),  # Add return policy URL
    path('contact_us/', contact_us, name='contact_us'), 
    path('shop_products/', shop_products, name='shop_products'), 
    path('products/', shop_products, name='products'), 
    path('cart/', cart, name='cart'),
    path('add_to_cart/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('remove_from_cart/<int:item_id>/', remove_from_cart, name='remove_from_cart'),
    path('privacypolicy/', privacypolicy, name='privacypolicy'),
    path('terms_conditions/', terms_conditions, name='terms_conditions'),
    path('protein-calculator/', protein_calculator, name='protein_calculator'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
