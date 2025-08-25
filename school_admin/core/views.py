from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from .forms import SignUpForm, SignInForm

# Remove the circular import: `import core.views`

# Create your views here.

def home(request):
    return render(request, 'home.html')

def sign_up(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)  # Automatically log in after signing up
            return redirect('home')
    else:
        form = SignUpForm()

    return render(request, 'sign_up.html', {'form': form})


def sign_in(request):
    if request.method == 'POST':
        form = SignInForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)  # Log the user in
                return redirect('home')  # Redirect to home or another page after logging in
            else:
                # Invalid login
                form.add_error(None, "Invalid credentials")
    else:
        form = SignInForm()

    return render(request, 'sign_in.html', {'form': form})


def log_out(request):
    logout(request)
    return redirect('home')
