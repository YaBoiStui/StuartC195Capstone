from django.shortcuts import render, redirect
from .models import RaceResult, Comment, Event
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout, authenticate
from django import forms


def home(request):
    """
    Render the home page with the latest 3 race results.

    Args:
        request (HttpRequest): The HTTP request object.

    Returns:
        HttpResponse: Rendered home page with race data.
    """
    top_races = RaceResult.objects.order_by('-date')[:3]
    return render(request, 'home.html', {'top_races': top_races})


def timeline(request):
    """
    Render the timeline page with all race results.

    Args:
        request (HttpRequest): The HTTP request object.

    Returns:
        HttpResponse: Rendered timeline page.
    """
    races = RaceResult.objects.order_by('-date')
    return render(request, 'timeline.html', {'races': races})


def register(request):
    """
    Handle user registration.

    - On GET: Show registration form.
    - On POST: Validate and create user, then log them in.

    Args:
        request (HttpRequest): The HTTP request object.

    Returns:
        HttpResponse: Registration page or redirect to home.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


def user_login(request):
    """
    Handle user login.

    - On POST: Authenticate credentials and log user in.
    - On GET: Render login page.

    Args:
        request (HttpRequest): The HTTP request object.

    Returns:
        HttpResponse: Login page or redirect to home.
    """
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')


def user_logout(request):
    """
    Log out the currently logged-in user.

    Args:
        request (HttpRequest): The HTTP request object.

    Returns:
        HttpResponseRedirect: Redirect to login page.
    """
    logout(request)
    return redirect('login')


@login_required
def add_comment(request, race_id):
    """
    Add a comment to a specific race result.

    Args:
        request (HttpRequest): The HTTP request object.
        race_id (int): ID of the race to comment on.

    Returns:
        HttpResponse: Comment form page or redirect to timeline.
    """
    race = RaceResult.objects.get(id=race_id)
    if request.method == "POST":
        text = request.POST['comment_text']
        Comment.objects.create(user=request.user, race_result=race,
                               comment_text=text)
        return redirect('timeline')
    return render(request, 'add_comment.html', {'race': race})


class RaceResultForm(forms.ModelForm):
    """
    Form for creating or updating a RaceResult object.
    """
    class Meta:
        model = RaceResult
        fields = ['race_name', 'date', 'position', 'car_used', 'notes']


@login_required
def add_race(request):
    """
    Add a new race result.

    - Only available to logged-in users.
    - On GET: Show empty race form.
    - On POST: Validate and save race result.

    Args:
        request (HttpRequest): The HTTP request object.

    Returns:
        HttpResponse: Form page or redirect to timeline.
    """
    if request.method == 'POST':
        form = RaceResultForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('timeline')
    else:
        form = RaceResultForm()
    return render(request, 'add_race.html', {'form': form})


def contact(request):
    """
    Render the contact page with a list of events.

    Args:
        request (HttpRequest): The HTTP request object.

    Returns:
        HttpResponse: Contact page with event data.
    """
    events = Event.objects.order_by('date')
    return render(request, 'contact.html', {'events': events})
