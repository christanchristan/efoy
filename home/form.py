# home/forms.py
from django import forms
from .models import BlogModel, transfer,Testimonies,test
from froala_editor.widgets import FroalaEditor

# Form for BlogModel

class BlogForm(forms.ModelForm):
    class Meta:
        model = BlogModel
        fields = ['title', 'content']  # Only title and content
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Blog Title'}),
            'content': FroalaEditor(),  # Use Froala editor for content
        }


# Form for transfer
class TransferForm(forms.ModelForm):
    class Meta:
        model = transfer
        fields = ['title', 'content', 'image']  # Include image if needed
        widgets = {
            'content': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Write your content here'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Title'}),
        }


# Form for transfer
class TestimoniesForm(forms.ModelForm):
    class Meta:
        model = Testimonies
        fields = ['title', 'content', 'image']  # Include image if needed
        widgets = {
            'content': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Write your content here'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Title'}),
        }


class TestForm(forms.ModelForm):
    class Meta:
        model = test
        fields = ['title', 'content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Testimony Title'}),
            'content': FroalaEditor(),  # ✅ Using Froala rich text editor
        }