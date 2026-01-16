from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Client, Contact

class ClientListView(ListView):
    # Представление для отображения списка клиентов
    model = Client
    template_name = 'clients/client_list.html'
    context_object_name = 'clients'

class ClientCreateView(CreateView):
    # Представление для создания нового клиента
    model = Client
    template_name = 'clients/client_form.html'
    fields = ['name', 'company', 'email', 'phone']
    success_url = reverse_lazy('client_list')

class ClientUpdateView(UpdateView):
    # Представление для редактирования клиента
    model = Client
    template_name = 'clients/client_form.html'
    fields = ['name', 'company', 'email', 'phone']
    success_url = reverse_lazy('client_list')

class ClientDeleteView(DeleteView):
    # Представление для удаления клиента
    model = Client
    template_name = 'clients/client_confirm_delete.html'
    success_url = reverse_lazy('client_list')

class ContactListView(ListView):
    # Представление для отображения списка контактов
    model = Contact
    template_name = 'clients/contact_list.html'
    context_object_name = 'contacts'

    def get_queryset(self):
        # Получить контакты для конкретного клиента или все контакты
        client_id = self.kwargs.get('client_id')
        if client_id:
            return Contact.objects.filter(client_id=client_id)
        return Contact.objects.all()

    def get_context_data(self, **kwargs):
        # Добавить клиента в контекст, если указан client_id
        context = super().get_context_data(**kwargs)
        client_id = self.kwargs.get('client_id')
        if client_id:
            context['client'] = get_object_or_404(Client, pk=client_id)
        return context

class ContactCreateView(CreateView):
    # Представление для создания нового контакта
    model = Contact
    template_name = 'clients/contact_form.html'
    fields = ['name', 'position', 'email', 'phone']

    def get_context_data(self, **kwargs):
        # Добавить список клиентов для выбора
        context = super().get_context_data(**kwargs)
        context['clients'] = Client.objects.all()
        return context

    def form_valid(self, form):
        # Установить клиента для контакта
        client_id = self.kwargs.get('client_id')
        if client_id:
            form.instance.client_id = client_id
        else:
            form.instance.client_id = self.request.POST.get('client')
        return super().form_valid(form)

    def get_success_url(self):
        # Перенаправить к списку контактов
        client_id = self.kwargs.get('client_id')
        if client_id:
            return reverse_lazy('contact_list', kwargs={'client_id': client_id})
        return reverse_lazy('contact_list')

class ContactUpdateView(UpdateView):
    # Представление для редактирования контакта
    model = Contact
    template_name = 'clients/contact_form.html'
    fields = ['name', 'position', 'email', 'phone']

    def get_success_url(self):
        # Перенаправить к списку контактов клиента
        client_id = self.object.client_id
        return reverse_lazy('contact_list', kwargs={'client_id': client_id})

class ContactDeleteView(DeleteView):
    # Представление для удаления контакта
    model = Contact
    template_name = 'clients/contact_confirm_delete.html'

    def get_success_url(self):
        # Перенаправить к списку контактов клиента
        client_id = self.object.client_id
        return reverse_lazy('contact_list', kwargs={'client_id': client_id})
