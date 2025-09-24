from django.shortcuts import render
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import EmailAuthentication, NoteForm
from .models import Profile, Note
from django.contrib.auth.decorators import login_required
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.utils import timezone
from django.core.files.storage import default_storage
from django.db.models.functions import Greatest

# Create your views here.
@login_required(login_url='login')
def index(request,username):
    recent_notes = (Note.objects.filter(user=request.user).annotate(latest_activity = Greatest('created_at','last_viewed_at')).order_by('-latest_activity'))
    return render(request, 'index.html', {"username":username, "recent_notes":recent_notes})

User = get_user_model()
def user_login(request):
    if request.method == 'POST':
        form = EmailAuthentication(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            try:
                user_obj= User.objects.get(email=email)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user= None
            
            if user is not None:
                auth_login(request, user)
                next_url = request.GET.get('next')
                if next_url:
                    return redirect(next_url)
                else:
                    return redirect('index', username=user.username)
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = EmailAuthentication()
    return render(request, 'login.html', {'form': form})
    
def signup(request):
    if request.method =='POST':
        username=request.POST['username']
        email= request.POST['email']
        password=request.POST['password']
        confirm_password=request.POST['confirm_password']
        profile_name=request.POST['profile_name']
        
        if password!=confirm_password:
            messages.info(request, "Passwords do not match")
            return redirect('signup')
        if User.objects.filter(username=username).exists():
            messages.info(request, "Username already exists")
            return redirect('signup')
        if User.objects.filter(email=email).exists():
            messages.info(request, "Email already exists")
            return redirect('signup')
        
        user=User.objects.create_user(username=username, email=email, password=password)
        user.save()
        
        profile = Profile.objects.create(user=user, profile_name=profile_name)
        profile.save()
        
        user=authenticate(request, username=username, password=password)
        if user:
            auth_login(request, user)
            return redirect('index', username = user.username)
        
    return render(request, 'signup.html')

def user_logout(request):
    auth_logout(request)
    return redirect('login')

def notes(request, note_id =None):
    if note_id:
        note = get_object_or_404(Note,user = request.user, id=note_id)
        note.last_viewed_at = timezone.now()
        note.save(update_fields=['last_viewed_at'])
    else:
        note = None
        
    if request.method == 'POST':
        if "delete" in request.POST and note:
            note.delete()
            return redirect("note_list_by_type", page_type=note.page_type)
        form=NoteForm(request.POST, request.FILES, instance=note)
        if form.is_valid():
            note = form.save(commit=False)
            if 'remove_cover' in request.POST:
                note.cover_photo = None
            note.user = request.user
            note.page_type =  request.POST.get("page_type", "todo")
            note.save()
            return redirect("note_list_by_type", page_type=note.page_type)
    else:
        form=NoteForm(instance=note)
    return render(request,'note_form.html', {'form':form})

# @csrf_exempt
# def image_upload(request):
#     if request.method == 'POST' and request.FILES.get('cover_photo'):
#         file = request.FILES['upload']
#         filename = default_storage.save(file.name, file)
#         file_url = default_storage.url(filename)  # This will include MEDIA_URL
#         return JsonResponse({'url': file_url})
#     return JsonResponse({'error': 'Invalid request'}, status=400)

def note_list(request, page_type=None):
    if page_type in ["todo", "project", "journal", "reading", "job"]:
        notes = Note.objects.filter(user=request.user, page_type=page_type).order_by("-created_at")
    else:
        notes = Note.objects.none()  # invalid page_type

    return render(request, "note_list.html", {"notes": notes})


