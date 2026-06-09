from django.urls import path
from .views import SignUpView, LoginView, logout_view, ProfileView, ChangePasswordView

urlpatterns = [
    path('sign-up/', SignUpView.as_view(), name='sign-up'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('change-pass/', ChangePasswordView.as_view(), name='change-pass')
]

