from django.contrib import admin

# Register your models here.
from . import models
from tinymce.widgets import TinyMCE



admin.site.register(models.profile)
admin.site.register(models.contact)
admin.site.register(models.wallet)



class pc_store_Admin(admin.ModelAdmin):
    list_display = ('name', 'Description', 'price',)
    
    formfield_overrides = {
        models.pc_store: {'widget': TinyMCE()},
    }
    
    
# Register store Model in Admin Panel, in order to search for product.
@admin.register(models.pc_store)
class pc_storesAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    
 
