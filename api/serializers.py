from rest_framework import serializers
from core.models import CaseFile, Evidence, WitnessReport, Tag, Entity, CaseEntity


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name"]


class EntitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Entity
        fields = ["id", "name", "entity_type", "description"]


class CaseEntitySerializer(serializers.ModelSerializer):
    entity = EntitySerializer(read_only=True)

    class Meta:
        model = CaseEntity
        fields = ["role", "entity"]


class EvidenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evidence
        fields = ["id", "evidence_type", "label", "found_at", "notes"]


class WitnessReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = WitnessReport
        fields = ["id", "witness_name", "statement", "credibility_score", "reported_at"]


class CaseFileListSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = CaseFile
        fields = [
            "id",
            "code",
            "title",
            "status",
            "threat_level",
            "season_ref",
            "occurred_at",
            "location_main",
            "tags",
        ]


class CaseFileDetailSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    case_entities = serializers.SerializerMethodField()
    evidences = EvidenceSerializer(many=True, read_only=True)
    witness_reports = WitnessReportSerializer(many=True, read_only=True)

    class Meta:
        model = CaseFile
        fields = [
            "id",
            "code",
            "title",
            "summary",
            "status",
            "threat_level",
            "season_ref",
            "occurred_at",
            "location_main",
            "tags",
            "case_entities",
            "evidences",
            "witness_reports",
        ]

    def get_case_entities(self, obj):
        qs = CaseEntity.objects.filter(casefile=obj).select_related("entity")
        return CaseEntitySerializer(qs, many=True).data
