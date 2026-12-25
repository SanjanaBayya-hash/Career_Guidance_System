import json
from pathlib import Path
from django.core.management.base import BaseCommand
from guidance.catalog import write_sample_dataset
from guidance.models import Career

class Command(BaseCommand):
    help='Load the attributed O*NET-based occupation catalogue and India pathway notes.'
    def handle(self,*args,**options):
        path=Path(__file__).resolve().parents[3]/'sample_data'/'careers.json'
        if not path.exists():
            write_sample_dataset(path)
        data=json.loads(path.read_text(encoding='utf-8'))
        slugs=[record['slug'] for record in data['roles']]
        Career.objects.exclude(slug__in=slugs).update(active=False)
        count=0
        for record in data['roles']:
            payload={key:value for key,value in record.items() if key!='slug'};payload['active']=True
            Career.objects.update_or_create(slug=record['slug'],defaults=payload)
            count+=1
        self.stdout.write(self.style.SUCCESS(f'Seeded {count} attributed occupation records.'))
