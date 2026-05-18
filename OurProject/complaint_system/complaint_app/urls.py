from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.ComplaintListView.as_view(), name='dashboard'),
    path('submit/', views.ComplaintCreateView.as_view(), name='submit_complaint'),
    path('complaint/<int:pk>/', views.ComplaintDetailView.as_view(), name='complaint_detail'),
    path('edit/<int:pk>/', views.ComplaintUpdateView.as_view(), name='edit_complaint'),
    path('delete/<int:pk>/', views.ComplaintDeleteView.as_view(), name='delete_complaint'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('update-status/<int:pk>/', views.update_status, name='update_status'),
]
