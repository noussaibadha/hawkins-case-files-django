from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Tag(TimeStampedModel):
    name = models.CharField(max_length=60, unique=True)

    def __str__(self):
        return self.name


class Entity(TimeStampedModel):
    ENTITY_TYPES = [
        ("PERSON", "Person"),
        ("CREATURE", "Creature"),
        ("ORG", "Organization"),
        ("PLACE", "Place"),
    ]
    name = models.CharField(max_length=120, unique=True)
    entity_type = models.CharField(max_length=10, choices=ENTITY_TYPES)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} ({self.entity_type})"


class CaseFile(TimeStampedModel):
    STATUS = [
        ("OPEN", "Open"),
        ("CLOSED", "Closed"),
        ("CLASSIFIED", "Classified"),
    ]
    SEASONS = [
        ("S1", "Season 1"),
        ("S2", "Season 2"),
        ("S3", "Season 3"),
        ("S4", "Season 4"),
    ]

    code = models.CharField(max_length=20, unique=True)  # HAW-1983-001
    title = models.CharField(max_length=200)
    summary = models.TextField()

    status = models.CharField(max_length=10, choices=STATUS, default="OPEN")
    threat_level = models.PositiveSmallIntegerField(default=1)  # 1..5
    occurred_at = models.DateField()
    season_ref = models.CharField(max_length=2, choices=SEASONS)

    location_main = models.CharField(max_length=200)

    tags = models.ManyToManyField(Tag, related_name="casefiles", blank=True)
    entities = models.ManyToManyField(Entity, through="CaseEntity", related_name="casefiles", blank=True)

    def __str__(self):
        return f"{self.code} - {self.title}"


class CaseEntity(TimeStampedModel):
    ROLES = [
        ("THREAT", "Threat"),
        ("SUSPECT", "Suspect"),
        ("VICTIM", "Victim"),
        ("WITNESS", "Witness"),
        ("INVESTIGATOR", "Investigator"),
        ("OTHER", "Other"),
    ]

    casefile = models.ForeignKey(CaseFile, on_delete=models.CASCADE)
    entity = models.ForeignKey(Entity, on_delete=models.CASCADE)
    role = models.CharField(max_length=15, choices=ROLES, default="OTHER")

    class Meta:
        unique_together = ("casefile", "entity", "role")

    def __str__(self):
        return f"{self.casefile.code} ↔ {self.entity.name} ({self.role})"


class WitnessReport(TimeStampedModel):
    casefile = models.ForeignKey(CaseFile, on_delete=models.CASCADE, related_name="witness_reports")
    witness_name = models.CharField(max_length=120)
    statement = models.TextField()
    credibility_score = models.PositiveSmallIntegerField(default=50)  # 0..100
    reported_at = models.DateTimeField()

    def __str__(self):
        return f"{self.witness_name} ({self.casefile.code})"


class Evidence(TimeStampedModel):
    EVIDENCE_TYPES = [
        ("PHOTO", "Photo"),
        ("AUDIO", "Audio"),
        ("VIDEO", "Video"),
        ("OBJECT", "Object"),
        ("DOC", "Document"),
        ("OTHER", "Other"),
    ]

    casefile = models.ForeignKey(CaseFile, on_delete=models.CASCADE, related_name="evidences")
    evidence_type = models.CharField(max_length=10, choices=EVIDENCE_TYPES, default="OTHER")
    label = models.CharField(max_length=200)
    found_at = models.DateTimeField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.label} ({self.casefile.code})"
.gitignore