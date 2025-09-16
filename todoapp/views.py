from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView, FormView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from .models import Task
from .forms import  SignupForm, TaskForm
from django.contrib.auth import login


class TaskListView(LoginRequiredMixin,ListView):
    model=Task
    template_name='task_list.html'
    context_object_name='tasks'

    def queryset(self):
        return Task.objects.filter(user=self.request.user)
    
class HomeView(TemplateView):
    template_name='home.html'

class AboutView(TemplateView):
    template_name='about.html'

class ContactView(TemplateView):
    template_name='contact.html'

class TaskCreateView(LoginRequiredMixin,CreateView):
    model=Task
    form_class=TaskForm
    template_name='taskform.html'
    success_url=reverse_lazy('tasklist')

    def form_valid(self, form):
        form.instance.user=self.request.user
        return super().form_valid(form)
    

class TaskUpdateView(LoginRequiredMixin,UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'taskform.html'
    success_url = reverse_lazy('tasklist')

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = "taskconfirmation.html"
    success_url = reverse_lazy("tasklist")

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)


    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)
    
class UserLoginView(LoginView):
    template_name = "login.html"

class UserLogoutView(LogoutView):
    next_page = "login"  

class SignUpView(FormView):
    template_name = "signup.html"
    form_class = SignupForm
    success_url = reverse_lazy("tasklist")

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect("tasklist")