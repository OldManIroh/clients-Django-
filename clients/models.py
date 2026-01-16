from django.db import models

class Client(models.Model):
    # Имя клиента
    name = models.CharField(max_length=100)
    # Название компании
    company = models.CharField(max_length=100)
    # Email клиента
    email = models.EmailField()
    # Телефон клиента
    phone = models.CharField(max_length=20)
    # Дата создания записи
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.company}"

class Contact(models.Model):
    # Связь с клиентом
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='contacts')
    # Имя контакта
    name = models.CharField(max_length=100)
    # Должность контакта
    position = models.CharField(max_length=100)
    # Email контакта
    email = models.EmailField()
    # Телефон контакта
    phone = models.CharField(max_length=20)
    # Дата создания записи
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.position}"
