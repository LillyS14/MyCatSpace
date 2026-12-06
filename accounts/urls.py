from django.contrib.auth import views
from django.urls import path, include

from accounts.views import profile_view, profile_update, register, DeleteUser

urlpatterns = [
    path("profile/<int:pk>/", include([
        path("", profile_view, name="profile"),
        path("update/", profile_update, name="update_profile"),
        path("delete/", DeleteUser.as_view(), name="delete_user")
    ])),
    path("register/", register, name="register"),
    path("login/", views.LoginView.as_view(), name="login"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path("password_change/", views.PasswordChangeView.as_view(), name="password_change"),
    path("password_change/done/", views.PasswordChangeDoneView.as_view(), name="password_change_done"),
    path("password_reset/", views.PasswordResetView.as_view(), name="password_reset"),
    path("password_reset/done/", views.PasswordResetDoneView.as_view(), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", views.PasswordResetConfirmView.as_view(), name="password_reset_confirm"),
    path("reset/done/", views.PasswordResetCompleteView.as_view(), name="password_reset_complete"),
]
