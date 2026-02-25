from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('', views.home, name='home'),
    path('html/', views.home, name='html'),

path('select-role/', views.select_role, name='select_role'),
path('dashboard/', views.dashboard_redirect, name='dashboard_redirect'),

    path('farmer/', views.farmer_dashboard, name='farmer_dashboard'),
    path('retailer/', views.retailer_dashboard, name='retailer_dashboard'),
    path('customer/', views.customer_dashboard, name='customer_dashboard'),
    path('ask-ai/', views.ai_page, name='ai_page'),
     path('agri/', views.agri, name='agri'),
    path('machine/', views.machine, name='machine'),
    path('fertilizer/', views.fertilizer, name='fertilizer'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('farmer-login/', views.farmer_login, name='farmer_login'),
    path('verify/', views.verify_product, name='verify_product'),
    path('upload-report/<int:id>/', views.upload_lab_report, name='upload_lab_report'),
    path('retailer-login/', views.retailer_login, name='retailer_login'),
    path('submit-rating/', views.submit_rating, name='submit_rating'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)