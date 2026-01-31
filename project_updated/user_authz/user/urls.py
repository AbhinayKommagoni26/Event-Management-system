from django.urls import path
from user import views

urlpatterns = [
    path('', views.home, name='home'),
    path('birthday/', views.birthday_page, name='birthday_page'),
    path('marriage/', views.marriage_page, name='marriage_page'),
    path('sangeet/', views.sangeet_page, name='sangeet_page'),

    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('customer/', views.customer_home, name='customer_home'),
    path('customer/book-event/', views.book_event, name='book_event'),
    path('customer/event/<uuid:event_id>/', views.view_event, name='view_event'),
    path('customer/event/<uuid:event_id>/delete/', views.delete_event, name='delete_event'),

    path('admin-panel/', views.admin_home, name='admin_home'),
    path('admin-panel/event/<uuid:event_id>/', views.admin_view_event, name='admin_view_event'),
    path('admin-panel/event/<uuid:event_id>/update/', views.update_event_status, name='update_event_status'),
]