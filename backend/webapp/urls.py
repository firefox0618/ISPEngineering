from django.urls import path

from .views import LandingPageView, LoginPageView, RegisterPageView, WorkspacePageView

urlpatterns = [
    path("", LandingPageView.as_view(), name="landing"),
    path("landing.html", LandingPageView.as_view(), name="landing-html"),
    path("login/", LoginPageView.as_view(), name="login-page"),
    path("index.html", LoginPageView.as_view(), name="login-html"),
    path("register/", RegisterPageView.as_view(), name="register-page"),
    path("register.html", RegisterPageView.as_view(), name="register-html"),
    path("workspace/", WorkspacePageView.as_view(), name="workspace"),
    path("workspace.html", WorkspacePageView.as_view(), name="workspace-html"),
]
