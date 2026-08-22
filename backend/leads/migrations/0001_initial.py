# Generated manually for the initial Lead model.
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="Lead", fields=[
        ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
        ("name", models.CharField(max_length=150)),
        ("company", models.CharField(blank=True, max_length=150)),
        ("email", models.EmailField(max_length=254)),
        ("phone", models.CharField(blank=True, max_length=40)),
        ("source", models.CharField(choices=[("website", "Website"), ("referral", "Referral"), ("cold_call", "Cold call")], max_length=20)),
        ("status", models.CharField(choices=[("new", "New"), ("contacted", "Contacted"), ("qualified", "Qualified"), ("won", "Won"), ("lost", "Lost")], default="new", max_length=20)),
        ("notes", models.TextField(blank=True)),
        ("created_at", models.DateTimeField(auto_now_add=True)),
        ("updated_at", models.DateTimeField(auto_now=True)),
    ], options={"ordering": ["-created_at"]})]
