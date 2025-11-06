from django.shortcuts import render,get_object_or_404
from django.contrib.auth.decorators import login_required

from travelapp.models import Destination

def home(request):
    dests=Destination.objects.all()
    return render(request, 'home.html',{'dests':dests})

@login_required(login_url='login')
def book_destination(request, dest_id):
    dest = get_object_or_404(Destination, id=dest_id)
    return render(request, 'book_destination.html', {'dest': dest})

