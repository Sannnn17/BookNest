from django.contrib import admin
from .models import Author, Category, Book, BorrowRecord, Wishlist


class MyAdminSite(admin.AdminSite):
    site_header = "Online Library Administration"
    site_title = "Online Library Admin"
    index_title = "Welcome to Online Library Admin"

    class Media:
        css = {
            'all': ('admin/css/custom.css',)
        }


admin.site = MyAdminSite(name='admin')


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'get_authors', 'category', 'copies', 'description')
    search_fields = ('title', 'authors__name', 'category__name', 'description')
    list_filter = ('category', 'authors')
    filter_horizontal = ('authors',)
    ordering = ('title',)

    def get_authors(self, obj):
        return ", ".join([author.name for author in obj.authors.all()])
    get_authors.short_description = 'Authors'


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'borrowed_date', 'returned_date', 'is_returned')
    list_filter = ('borrowed_date', 'returned_date', 'book__category')
    search_fields = ('user__username', 'book__title')
    ordering = ('-borrowed_date',)
    readonly_fields = ('borrowed_date',)


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'added_date')
    list_filter = ('added_date', 'book__category')
    search_fields = ('user__username', 'book__title')
    ordering = ('-added_date',)
    readonly_fields = ('added_date',)
