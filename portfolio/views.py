
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout
from .models import *  
from .forms import *
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    return render(request,'index.html')



def registration(request):

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            password = form.cleaned_data.get('password1')

            user = form.save(commit=False)
            user.set_password(password)
            user.save()

            return redirect('userLogin')

    else:
        form = RegistrationForm()

    return render(request, 'registation.html', {'form': form})




def userLogin(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = authenticate(
                username=username,
                password=password
            )

            if user:
                login(request, user)
                return redirect('home')
    else:
        form = LoginForm()

    return render(request, 'loginForm.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect ('userLogin')
@login_required
def contact(request):

    if request.method == "POST":

        form = ContactForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("contact")

    else:

        form = ContactForm()

    return render(request,"contact.html",{"form": form})
@login_required
def cv(request):

    portfolio = Portfolio.objects.get()

    return render(request, "cv.html", {"portfolio": portfolio})

@login_required
def dashboard(request):
    if not request.user.is_staff:
        return redirect("home")

    portfolio = Portfolio.objects.get()

    return render( request, "dashboard.html",{"portfolio": portfolio,})
@login_required
def portfolioUpdate(request):

    if not request.user.is_staff:
        return redirect("home")

    portfolio = Portfolio.objects.get()

    if request.method == "POST":

        form = PortfolioForm(request.POST, instance=portfolio)

        if form.is_valid():
            form.save()
            return redirect("dashboard")

    else:
        form = PortfolioForm( instance=portfolio )

    return render( request,"update_portfolio.html",{ "form": form})
