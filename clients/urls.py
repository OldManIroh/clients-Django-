from django.urls import path
from . import views

# URL-шаблоны для приложения clients
urlpatterns = [
    # Список клиентов
    path('', views.ClientListView.as_view(), name='client_list'),
    # Добавление клиента
    path('client/add/', views.ClientCreateView.as_view(), name='client_create'),
    # Редактирование клиента
    path('client/<int:pk>/edit/', views.ClientUpdateView.as_view(), name='client_update'),
    # Удаление клиента
    path('client/<int:pk>/delete/', views.ClientDeleteView.as_view(), name='client_delete'),
    # Список всех контактов
    path('contacts/', views.ContactListView.as_view(), name='contact_list'),
    # Список контактов для конкретного клиента
    path('client/<int:client_id>/contacts/', views.ContactListView.as_view(), name='contact_list'),
    # Добавление контакта
    path('contact/add/', views.ContactCreateView.as_view(), name='contact_create'),
    # Добавление контакта для конкретного клиента
    path('client/<int:client_id>/contact/add/', views.ContactCreateView.as_view(), name='contact_create'),
    # Редактирование контакта
    path('contact/<int:pk>/edit/', views.ContactUpdateView.as_view(), name='contact_update'),
    # Удаление контакта
    path('contact/<int:pk>/delete/', views.ContactDeleteView.as_view(), name='contact_delete'),
]
