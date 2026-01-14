from django.contrib import admin
from . models import User
# Register your models here.
class UserAdmin(admin.ModelAdmin):
    list_display = ['username','email', 'role', 'created_at']
    search_fields = ['email', 'role', 'username']
admin.site.register(User, UserAdmin)