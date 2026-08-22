from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from leads.models import Lead

class Command(BaseCommand):
    help = "Create a demo user and representative CRM leads."
    def handle(self, *args, **options):
        user, created = User.objects.get_or_create(username="demo")
        user.set_password("demo12345")
        user.save()
        data = [
            {"name":"Aarav Shah","company":"Northstar Labs","email":"aarav@northstar.example","phone":"+91 98765 43210","source":"website","status":"qualified","notes":"Requested a product demo. Interested in team reporting, but mentioned a limited Q3 budget."},
            {"name":"Maya Chen","company":"Brightline","email":"maya@brightline.example","phone":"+1 555 010 3399","source":"referral","status":"contacted","notes":"Referred by an existing customer. First discovery call scheduled for Thursday."},
            {"name":"Leo Martin","company":"Civic Works","email":"leo@civic.example","phone":"+44 20 7946 0123","source":"cold_call","status":"new","notes":"Left voicemail after introductory cold call."},
        ]
        for fields in data: Lead.objects.get_or_create(email=fields["email"], defaults=fields)
        self.stdout.write(self.style.SUCCESS("Demo user (demo/demo12345) and sample leads are ready."))
