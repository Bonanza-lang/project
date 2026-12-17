from django.shortcuts import render, redirect, get_object_or_404


# Create your views here.
def sign_in(request):
    return render(request, 'users/sign_in_form.html')

def sign_up(request):
    return render(request, 'users/sign_up_form.html')