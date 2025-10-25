from django.contrib import admin
from django.utils.html import format_html
from app_shop.models import Category, Product


# Register your models here.

#========= CATEGORY
class ProductInline(admin.TabularInline):
    model = Product
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ['name', 'description']
    inlines = [ProductInline]


#=========== PRODUCT
def apply_discount(modeladmin, request, queryset):
    for product in queryset:
        product.price = product.price * 0.9
        product.save()
    modeladmin.message_user(request, 'Giảm giá 10% cho các sản phẩm được chọn')    

apply_discount.short_description = 'Giảm giá 10%%'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    #list_display = ['name', 'price', 'published_date', 'category']
    list_display = ['e_name', 'e_price', 'e_published_date', 'e_category', 'e_image']
    search_fields = ['name', 'description', 'category__name']
    list_filter = ['category', 'published_date']
    list_per_page = 10
    actions = [apply_discount]

    @admin.display(description='Tên sản phẩm')
    def e_name(self, obj):
        return f'{obj.name}'
    
    @admin.display(description='Giá bán')
    def e_price(self, obj):
        return '{:,}'.format(obj.price)
    
    @admin.display(description='Ngày đăng')
    def e_published_date(self, obj):
        return f'{obj.published_date.strftime("%d-%m-%Y %H:%M:%S")}'
    
    @admin.display(description='Danh mục')
    def e_category(self, obj):
        return f'{obj.category}'
    
    @admin.display(description='Hình ảnh sản phẩm')
    def e_image(self, obj):
        return format_html(f'<img src="{obj.image.url}" alt="{obj.name}" height="100"')

admin.site.site_header = 'Coffeeshop Admin'

#admin.site.register(Category)
#admin.site.register(Product)

