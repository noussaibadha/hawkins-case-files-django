import random
from datetime import datetime, timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone
from faker import Faker

from core.models import CaseFile, Tag, Entity, CaseEntity, Evidence, WitnessReport


class Command(BaseCommand):
    help = "Seed database with Stranger Things CaseFiles (S1-S4) demo data"

    def add_arguments(self, parser):
        parser.add_argument("--cases", type=int, default=25)

    def handle(self, *args, **options):
        fake = Faker("en_US")
        n_cases = options["cases"]

        tags_pool = [
            "UpsideDown", "Gate", "MissingPerson", "Possession", "Experiment",
            "CoverUp", "Contamination", "ElectromagneticAnomaly", "Classified",
        ]

        entities_pool = [
            ("Eleven", "PERSON"),
            ("Hopper", "PERSON"),
            ("Joyce", "PERSON"),
            ("Hawkins National Laboratory", "ORG"),
            ("Hawkins", "PLACE"),
            ("The Upside Down", "PLACE"),
            ("Demogorgon", "CREATURE"),
            ("Mind Flayer", "CREATURE"),
        ]

        # Create tags/entities if not exists
        tags = [Tag.objects.get_or_create(name=t)[0] for t in tags_pool]
        entities = [Entity.objects.get_or_create(name=n, entity_type=tp)[0] for n, tp in entities_pool]

        CaseFile.objects.all().delete()  # simple pour dev (tu peux enlever si tu veux)

        seasons = ["S1", "S2", "S3", "S4"]
        statuses = ["OPEN", "CLOSED", "CLASSIFIED"]

        base_date = datetime(1983, 1, 1)

        for i in range(1, n_cases + 1):
            season = random.choice(seasons)
            year = {"S1": 1983, "S2": 1984, "S3": 1985, "S4": 1986}[season]

            occurred_at = (base_date.replace(year=year) + timedelta(days=random.randint(1, 320))).date()

            case = CaseFile.objects.create(
                code=f"HAW-{year}-{i:03d}",
                title=fake.sentence(nb_words=5).rstrip("."),
                summary=fake.paragraph(nb_sentences=4),
                status=random.choice(statuses),
                threat_level=random.randint(1, 5),
                occurred_at=occurred_at,
                season_ref=season,
                location_main=random.choice(["Hawkins", "Hawkins Lab", "Forest", "Downtown", "Mall Area"]),
            )

            # add tags
            case.tags.set(random.sample(tags, k=random.randint(2, 5)))

            # link entities with roles
            for ent in random.sample(entities, k=random.randint(2, 4)):
                CaseEntity.objects.create(
                    casefile=case,
                    entity=ent,
                    role=random.choice(["THREAT", "WITNESS", "VICTIM", "INVESTIGATOR", "OTHER"]),
                )

            # evidences
            for _ in range(random.randint(1, 4)):
                Evidence.objects.create(
                    casefile=case,
                    evidence_type=random.choice(["PHOTO", "AUDIO", "DOC", "OBJECT", "OTHER"]),
                    label=fake.sentence(nb_words=4).rstrip("."),
                    found_at=timezone.now() - timedelta(days=random.randint(1, 1200)),
                    notes=fake.sentence(nb_words=10),
                )

            # witness reports
            for _ in range(random.randint(1, 3)):
                WitnessReport.objects.create(
                    casefile=case,
                    witness_name=fake.name(),
                    statement=fake.paragraph(nb_sentences=3),
                    credibility_score=random.randint(30, 95),
                    reported_at=timezone.now() - timedelta(days=random.randint(1, 1200)),
                )

        self.stdout.write(self.style.SUCCESS(f"✅ Seed OK: {n_cases} casefiles created."))
