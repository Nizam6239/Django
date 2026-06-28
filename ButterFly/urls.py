
from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_butterfly, name='all_butterfly'),
    path('<int:butterfly_id>/', views.butterfly_detail, name='butterfly_detail'),
    path('butterflyStore/', views.butterfly_store_views, name='butterfly_store'),
]