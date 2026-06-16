from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoryForm, CollectionForm, PhotoForm
from .models import Category, Collection, Photo

from rest_framework import viewsets
from .serializers import (PhotoSerializer, CategorySerializer, CollectionSerializer)

def home(request):
    photos = Photo.objects.select_related('category').all()
    featured = Photo.objects.filter(is_featured=True)

    return render(request, 'public/home.html', {
        'photos': photos,
        'featured': featured,
    })


def gallery_page(request):
    category_slug = request.GET.get('category')
    photos = Photo.objects.all()

    if category_slug:
        photos = photos.filter(category__slug=category_slug)

    return render(request, 'public/gallery.html', {
        'photos': photos,
        'categories': Category.objects.all(),
        'selected_category': category_slug,
    })


def photo_detail(request, id):
    return render(request, 'public/detail.html', {
        'photo': get_object_or_404(Photo, id=id)
    })


def admin_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request, user)
            return redirect('dashboard')

        return render(
            request,
            'dashboard/login.html',
            {'error': 'Invalid username or password'}
        )

    return render(request, 'dashboard/login.html')


def admin_logout(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    return render(request, 'dashboard/dashboard.html', {
        'total_photos': Photo.objects.count(),
        'total_categories': Category.objects.count(),
        'total_collections': Collection.objects.count(),
        'featured_photos': Photo.objects.filter(is_featured=True).count(),
        'recent_photos': Photo.objects.order_by('-created_at')[:5],
        'featured_preview': Photo.objects.filter(is_featured=True)[:5],
        'recent_activities': Photo.objects.order_by('-created_at')[:8],
    })


@login_required
def photo_list(request):
    photos = Photo.objects.all().order_by('-id')

    search = request.GET.get('search', '')
    featured = request.GET.get('featured')

    if search:
        photos = photos.filter(title__icontains=search)

    if featured:
        photos = photos.filter(is_featured=True)

    paginator = Paginator(photos, 6)
    photos = paginator.get_page(request.GET.get('page'))

    return render(request, 'dashboard/photo_list.html', {
        'photos': photos,
        'search': search,
        'featured_mode': featured,
    })


@login_required
def photo_create(request):
    form = PhotoForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        messages.success(request, 'Photo berhasil ditambahkan!')
        return redirect('photo_list')

    return render(request, 'dashboard/photo_form.html', {'form': form})


@login_required
def photo_update(request, id):
    photo = get_object_or_404(Photo, id=id)

    form = PhotoForm(
        request.POST or None,
        request.FILES or None,
        instance=photo
    )

    if form.is_valid():
        form.save()
        messages.success(request, 'Photo berhasil diupdate!')
        return redirect('photo_list')

    return render(request, 'dashboard/photo_form.html', {'form': form})


@login_required
def photo_delete(request, id):
    get_object_or_404(Photo, id=id).delete()
    messages.success(request, 'Photo berhasil dihapus!')
    return redirect('photo_list')


@login_required
def category_list(request):
    return render(request, 'dashboard/category_list.html', {
        'categories': Category.objects.all()
    })


@login_required
def category_add(request):
    form = CategoryForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, 'Category berhasil ditambahkan!')
        return redirect('category_list')

    return render(request, 'dashboard/category_form.html', {
        'form': form,
        'title': 'Add Category'
    })


@login_required
def category_edit(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)

    if form.is_valid():
        form.save()
        messages.success(request, 'Category berhasil diupdate!')
        return redirect('category_list')

    return render(request, 'dashboard/category_form.html', {
        'form': form,
        'title': 'Edit Category'
    })


@login_required
def category_delete(request, id):
    get_object_or_404(Category, id=id).delete()
    messages.success(request, 'Category berhasil dihapus!')
    return redirect('category_list')


@login_required
def collection_list(request):
    return render(request, 'dashboard/collection_list.html', {
        'collections': Collection.objects.all()
    })


@login_required
def collection_add(request):
    form = CollectionForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        messages.success(request, 'Collection berhasil ditambahkan!')
        return redirect('collection_list')

    return render(request, 'dashboard/collection_form.html', {
        'form': form,
        'title': 'Add Collection'
    })


@login_required
def collection_edit(request, id):
    collection = get_object_or_404(Collection, id=id)

    form = CollectionForm(
        request.POST or None,
        request.FILES or None,
        instance=collection
    )

    if form.is_valid():
        form.save()
        messages.success(request, 'Collection berhasil diupdate!')
        return redirect('collection_list')

    return render(request, 'dashboard/collection_form.html', {
        'form': form,
        'title': 'Edit Collection'
    })


@login_required
def collection_delete(request, id):
    get_object_or_404(Collection, id=id).delete()
    messages.success(request, 'Collection berhasil dihapus!')
    return redirect('collection_list')


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CollectionViewSet(viewsets.ModelViewSet):
    queryset = Collection.objects.all()
    serializer_class = CollectionSerializer


class PhotoViewSet(viewsets.ModelViewSet):
    queryset = Photo.objects.all()
    serializer_class = PhotoSerializer