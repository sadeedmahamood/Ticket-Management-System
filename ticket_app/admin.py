from django.contrib import admin
from . models import Ticket
# Register your models here.
class AdminTicket(admin.ModelAdmin):
    list_display = ['created_by','assigned_to', 'title', 'description', 'priority','status', 'created_at']
    search_fields = ['title', 'priority','status']
admin.site.register(Ticket, AdminTicket)