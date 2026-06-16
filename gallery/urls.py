from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()

router.register(r'categories', views.CategoryViewSet)
router.register(r'collections', views.CollectionViewSet)
router.register(r'photos', views.PhotoViewSet)

urlpatterns = [

    # Public
    path('', views.home, name='home'),
    path('gallery/', views.gallery_page, name='gallery'),
    path('photo/<int:id>/', views.photo_detail, name='photo_detail'),

    # Authentication
    path('login/', views.admin_login, name='login'),
    path('logout/', views.admin_logout, name='logout'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Photo Management
    path('dashboard/photos/', views.photo_list, name='photo_list'),
    path('dashboard/photos/add/', views.photo_create, name='photo_create'),
    path('dashboard/photos/edit/<int:id>/', views.photo_update, name='photo_update'),
    path('dashboard/photos/delete/<int:id>/', views.photo_delete, name='photo_delete'),

    # Category Management
    path('dashboard/categories/', views.category_list, name='category_list'),
    path('dashboard/categories/add/', views.category_add, name='category_add'),
    path('dashboard/categories/edit/<int:id>/', views.category_edit, name='category_edit'),
    path('dashboard/categories/delete/<int:id>/', views.category_delete, name='category_delete'),

    # Collection Management
    path('dashboard/collections/', views.collection_list, name='collection_list'),
    path('dashboard/collections/add/', views.collection_add, name='collection_add'),
    path('dashboard/collections/edit/<int:id>/', views.collection_edit, name='collection_edit'),
    path('dashboard/collections/delete/<int:id>/', views.collection_delete, name='collection_delete'),

    # API
    path('api/', include(router.urls)),
]