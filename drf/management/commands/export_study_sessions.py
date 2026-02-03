from django.core.management.base import BaseCommand
from core.models import Subject,StudySession
from pathlib import Path
import pandas as pd

class Command(BaseCommand):
    help = "Export all StudySessions to a CSV file"

    def handle(self, *args, **options):
        queryset = StudySession.objects.all().values(
            "id","subject","datetime","duration_minutes","notes"
        )
        #return super().handle(*args, **options)
        if not queryset.exists():
            self.stdout.write(self.style.WARNING("No study sessions found"))
            return

        df = pd.DataFrame.from_records(queryset)
        output_dir = Path("exports")
        output_dir.mkdir(exist_ok=True)
        output_file = output_dir / "study_sessions.csv"
        df.to_csv(output_file,index=False)
        self.stdout.write(
            self.style.SUCCESS(
                f"Exported"
            )
        )