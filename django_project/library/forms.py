from django import forms
from .models import Book, Author, Category
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class BookForm(forms.ModelForm):
    authors = forms.ModelMultipleChoiceField(
        queryset=Author.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    new_authors = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'Enter new authors, one per line'}),
        required=False,
        help_text="Enter new authors not in the list above, one per line."
    )
    new_category = forms.CharField(
        max_length=100,
        required=False,
        help_text="Enter a new category if not in the list above."
    )

    class Meta:
        model = Book
        fields = ['title', 'category', 'description', 'copies']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.all()
        self.fields['category'].required = False

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get('category')
        new_category = cleaned_data.get('new_category')
        if not category and not new_category:
            raise forms.ValidationError("Please select an existing category or enter a new one.")
        return cleaned_data

    def save(self, commit=True):
        book = super().save(commit=False)
        if commit:
            # Handle new category
            new_category_name = self.cleaned_data.get('new_category')
            if new_category_name:
                category, created = Category.objects.get_or_create(name=new_category_name.strip())
                book.category = category
            book.save()
            # Handle new authors
            new_authors_text = self.cleaned_data.get('new_authors')
            if new_authors_text:
                new_authors = [name.strip() for name in new_authors_text.split('\n') if name.strip()]
                for author_name in new_authors:
                    author, created = Author.objects.get_or_create(name=author_name)
                    book.authors.add(author)
        return book


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']