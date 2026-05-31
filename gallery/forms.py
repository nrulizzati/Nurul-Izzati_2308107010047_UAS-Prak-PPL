from django import forms
from .models import Photo, Category, Collection

FORM_CONTROL = 'w-full p-3 rounded-xl border border-blue-100 focus:outline-none focus:ring-2 focus:ring-blue-300'


class PhotoForm(forms.ModelForm):

    class Meta:
        model = Photo
        fields = ['title', 'image', 'description', 'category', 'collection', 'is_featured']

        widgets = {
            'title': forms.TextInput(attrs={'class': FORM_CONTROL}),
            'description': forms.Textarea(attrs={'class': FORM_CONTROL, 'rows': 4}),
            'category': forms.Select(attrs={'class': FORM_CONTROL}),
            'collection': forms.Select(attrs={'class': FORM_CONTROL}),
        }


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = ['name', 'slug', 'description']

        widgets = {
            'name': forms.TextInput(attrs={'class': FORM_CONTROL}),
            'slug': forms.TextInput(attrs={'class': FORM_CONTROL}),
            'description': forms.Textarea(attrs={'class': FORM_CONTROL, 'rows': 4}),
        }


class CollectionForm(forms.ModelForm):

    class Meta:
        model = Collection
        fields = ['name', 'cover_image', 'description']

        widgets = {
            'name': forms.TextInput(attrs={'class': FORM_CONTROL}),
            'description': forms.Textarea(attrs={'class': FORM_CONTROL, 'rows': 4}),
        }