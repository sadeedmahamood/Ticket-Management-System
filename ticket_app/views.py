from django.http import HttpResponse
from django.shortcuts import  get_object_or_404, redirect, render
from user_app.models import User
from .models import Ticket, Comment
from django.contrib.auth import login,authenticate

# Create your views here.

def create_ticket(request):
   if not request.user.is_authenticated:
      return redirect('login_page')
   
   if request.user.role != 'USER':
      return redirect('home')
   
   if request.method == 'POST':
      title = request.POST.get('title')
      description = request.POST.get('description')
      priority = request.POST.get('priority')
      Ticket.objects.create(created_by = request.user, title = title, description = description, priority = priority)
      return redirect('home')
   return render(request, 'user_home.html')

# def view_ticket(request, pk):
#    if not request.user.is_authenticated:
#       return redirect('login_page')
   
#    if request.user.role == 'USER':
#       tic = get_object_or_404(Ticket, created_by = request.user, pk = pk)
#    elif request.user.role == 'AGENT':
#       tic = get_object_or_404(Ticket,assigned_to = request.user, pk = pk)
#    else:
#       return redirect('home')

#    return render(request, 'view_ticket_details.html',{
#       'tic' : tic
#    })

def view_ticket(request, pk):

    if not request.user.is_authenticated:
        return redirect('login_page')

    ticket = get_object_or_404(Ticket, pk=pk)

    if request.user.role == 'USER' and ticket.created_by != request.user:
        return redirect('home')

    if request.user.role == 'AGENT' and ticket.assigned_to != request.user:
        return redirect('home')

    comments = ticket.comments.all()

    if request.method == 'POST':
        message = request.POST.get('message')
        if message:
            Comment.objects.create(
                author=request.user,
                ticket=ticket,
                message=message
            )
        return redirect('view_ticket', pk=pk)

    return render(request, 'view_ticket_details.html', {
        'ticket': ticket,
        'comments': comments
    })



       
       
def update_ticket(request, pk):
   if not request.user.is_authenticated:
      return redirect('login_page')
   
   if request.user.role != 'AGENT':
      return redirect('home')
   
   ticket = get_object_or_404(Ticket,assigned_to = request.user, pk = pk)

   if request.method == 'POST':
      new_status = request.POST.get('status')

      AVL_STATUS = ['RESOLVED','IN_PROGRESS']

      if new_status in AVL_STATUS:
         ticket.status = new_status
         ticket.save()

      return redirect('home')
   return render(request,'update_ticket.html', {
      'ticket':ticket
   })


def assign_agent(request, pk):
   if not request.user.is_authenticated:
      return redirect('login_page')
   
   if request.user.role != 'ADMIN':
      return redirect('home')
   
   ticket = get_object_or_404(Ticket, pk = pk)

   agents = User.objects.filter(role='AGENT')

   if request.method == 'POST':
      agent_id = request.POST.get('agent_id')
      agent = get_object_or_404(User, id = agent_id, role='AGENT')

      ticket.assigned_to = agent
      ticket.status = 'IN_PROGRESS'
      ticket.save()
      return redirect('home')
   
   return render(request,'assign_ticket.html',{
      'ticket' : ticket,
      'agents' : agents,
    })
    
    
def delete_ticket(request, pk):
   if not request.user.is_authenticated:
      return redirect('login_page')
   
   ticket = get_object_or_404(Ticket, pk = pk, created_by = request.user)
   ticket.delete()
   return redirect('home')