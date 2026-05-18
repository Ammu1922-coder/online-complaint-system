from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import JsonResponse
from .models import Complaint, STATUS_CHOICES, CATEGORY_CHOICES
from .forms import ComplaintForm, RegisterForm

def home(request):
    return render(request, 'home.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Account created!')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

@login_required
def logout_view(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('home')

class ComplaintListView(LoginRequiredMixin, ListView):
    model = Complaint
    template_name = 'user_dashboard.html'
    context_object_name = 'complaints'

    def get_queryset(self):
        return Complaint.objects.filter(user=self.request.user).order_by('-created_at')

class ComplaintDetailView(LoginRequiredMixin, DetailView):
    model = Complaint
    template_name = 'complaint_detail.html'
    context_object_name = 'complaint'

    def get_queryset(self):
        return Complaint.objects.filter(user=self.request.user)

class ComplaintCreateView(LoginRequiredMixin, CreateView):
    model = Complaint
    form_class = ComplaintForm
    template_name = 'submit.html'
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class ComplaintUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Complaint
    form_class = ComplaintForm
    template_name = 'submit.html'
    success_url = reverse_lazy('dashboard')

    def test_func(self):
        complaint = self.get_object()
        return self.request.user == complaint.user and complaint.status == 'Pending'

class ComplaintDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Complaint
    template_name = 'complaint_confirm_delete.html'
    success_url = reverse_lazy('dashboard')

    def test_func(self):
        complaint = self.get_object()
        return self.request.user == complaint.user and complaint.status == 'Pending'

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('dashboard')
    complaints = Complaint.objects.all().order_by('-created_at')
    status_filter = request.GET.get('status')
    category_filter = request.GET.get('category')
    if status_filter:
        complaints = complaints.filter(status=status_filter)
    if category_filter:
        complaints = complaints.filter(category=category_filter)
    context = {
        'complaints': complaints,
        'status_choices': STATUS_CHOICES,
        'category_choices': CATEGORY_CHOICES,
    }
    return render(request, 'admin_dashboard.html', context)

@login_required
def update_status(request, pk):
    if not request.user.is_staff:
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    if request.method == 'POST':
        complaint = get_object_or_404(Complaint, pk=pk)
        new_status = request.POST.get('status')
        complaint.status = new_status
        complaint.save()
        return JsonResponse({'success': True, 'status': new_status})
    return JsonResponse({'error': 'Invalid request'}, status=400)

