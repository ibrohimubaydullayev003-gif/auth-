from django.shortcuts import render, redirect
from django.views import View
from .models import CustomUser
from .forms import UserForm, LoginForm, ChangePasswordForm
from django.contrib.auth import authenticate, login, logout
from django.core.exceptions import ValidationError
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
# Create your views here.

class SignUpView(View):
    def get(self, request):
        form = UserForm()
        return render(request, 'accounts/signup.html', context={'form':form})
        

    def post(self, request):
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
            

        
        return render(request, 'accounts/signup.html', context={'form':form})

    
        
def home(request):
    return render(request, 'home.html')



class LoginView(View):
    def get(self, request):
        form = LoginForm()
        return render(request, 'accounts/login.html', {'form': form})
    
    
    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            user = authenticate(username=username, password=password)
            
            if not user:
                raise ValidationError('Username yoki parol xato')
            
            
            login(request, user)
            
            return redirect('home')
            
        return render(request, 'accounts/login.html', {'form': form})


@login_required()
def logout_view(request):
    logout(request)
    return redirect('home')



class ProfileView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'accounts/profile.html') 
    

class ChangePasswordView(View):
    def get(self, request):
        form = ChangePasswordForm()
        return render(request, 'accounts/change_pass.html', {'form': form})
    
    def post(self, request):
        form = ChangePasswordForm(request.POST)
        if form.is_valid():
            old_password = form.cleaned_data.get('old_password')
            new_password = form.cleaned_data.get('new_password')
            
            user = authenticate(username = request.user.username, password=old_password)
            if not user:
                raise ValidationError('eski parol xato')
            
            user.set_password(new_password)
            user.save()
            
            return redirect('profile')
        
        return render(request, 'accounts/change_pass.html', {'form': form})

            
            

    