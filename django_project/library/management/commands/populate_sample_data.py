from django.core.management.base import BaseCommand
from library.models import Author, Category, Book

class Command(BaseCommand):
    help = 'Populate sample data for the library'

    def handle(self, *args, **options):
        # Create categories
        categories = [
            'Fiction',
            'Non-Fiction',
            'Science Fiction',
            'Mystery',
            'Romance',
            'Biography',
            'History',
            'Technology',
            'Self-Help',
            'Children'
        ]
        
        for cat_name in categories:
            Category.objects.get_or_create(name=cat_name)
        
        # Create authors
        authors = [
            'J.K. Rowling',
            'George Orwell',
            'Jane Austen',
            'Mark Twain',
            'Agatha Christie',
            'Stephen King',
            'Toni Morrison',
            'Haruki Murakami',
            'Maya Angelou',
            'Ernest Hemingway'
        ]
        
        for author_name in authors:
            Author.objects.get_or_create(name=author_name)
        
        # Create sample books
        books_data = [
            {
                'title': 'Harry Potter and the Philosopher\'s Stone',
                'authors': ['J.K. Rowling'],
                'category': 'Fiction',
                'description': 'The first book in the Harry Potter series.',
                'copies': 5
            },
            {
                'title': '1984',
                'authors': ['George Orwell'],
                'category': 'Fiction',
                'description': 'A dystopian novel about totalitarianism.',
                'copies': 3
            },
            {
                'title': 'Pride and Prejudice',
                'authors': ['Jane Austen'],
                'category': 'Romance',
                'description': 'A classic romance novel.',
                'copies': 4
            },
            {
                'title': 'The Adventures of Huckleberry Finn',
                'authors': ['Mark Twain'],
                'category': 'Fiction',
                'description': 'An adventure novel along the Mississippi River.',
                'copies': 2
            },
            {
                'title': 'Murder on the Orient Express',
                'authors': ['Agatha Christie'],
                'category': 'Mystery',
                'description': 'A famous detective novel by Hercule Poirot.',
                'copies': 3
            }
        ]
        
        for book_data in books_data:
            category = Category.objects.get(name=book_data['category'])
            book, created = Book.objects.get_or_create(
                title=book_data['title'],
                defaults={
                    'category': category,
                    'description': book_data['description'],
                    'copies': book_data['copies']
                }
            )
            if created:
                for author_name in book_data['authors']:
                    author = Author.objects.get(name=author_name)
                    book.authors.add(author)
        
        self.stdout.write(self.style.SUCCESS('Successfully populated sample data'))