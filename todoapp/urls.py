from django.urls import path
from .views import AboutView, ContactView, HomeView, SignUpView, TaskCreateView, TaskListView ,TaskUpdateView ,TaskDeleteView, UserLoginView, UserLogoutView

urlpatterns = [
    path('tasks', TaskListView.as_view(), name='tasklist'),
    path('',HomeView.as_view(),name='home'),
    path('about',AboutView.as_view(),name='about'),
    path('contact',ContactView.as_view(),name='Contact'),
    path('Createform',TaskCreateView.as_view(),name='taskform'),
    path('updateform/<int:pk>/', TaskUpdateView.as_view(), name='taskupdate'),
    path('deleteform/<int:pk>/', TaskDeleteView.as_view(), name='taskdelete'),

    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("signup/", SignUpView.as_view(), name="signup"),
]


