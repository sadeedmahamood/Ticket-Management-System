from django.urls import path
from . import views
urlpatterns = [
    path('create_ticket/',views.create_ticket, name='create_ticket'),
    # path('view_my_tickets/',views.view_my_tickets, name='view_my_tickets'),
    # path('agent_ticket_view/',views.agent_ticket_view, name='agent_ticket_view'),
    path('update_ticket/<int:pk>/',views.update_ticket, name='update_ticket'),
    path('assign_agent/<int:pk>/',views.assign_agent, name='assign_agent'),
    # path('view_comment/<int:pk>?',views.view_comment, name='view_comment'),
    path('view_ticket/<int:pk>/',views.view_ticket, name='view_ticket'),
    path('delete_ticket/<int:pk>/',views.delete_ticket, name='delete_ticket'),
    # path('admin_ticket_view/',views.admin_ticket_view, name='admin_ticket_view'),
]
