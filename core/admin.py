import csv
import json

from django.contrib import admin
from django.http import HttpResponse

from .models import (
    CaseFile,
    Evidence,
    WitnessReport,
    Entity,
    Tag,
    CaseEntity,
)


# -------------------------
# Inlines (1-N + N-N pivot)
# -------------------------

class EvidenceInline(admin.TabularInline):
    model = Evidence
    extra = 0


class WitnessInline(admin.TabularInline):
    model = WitnessReport
    extra = 0


class CaseEntityInline(admin.TabularInline):
    model = CaseEntity
    extra = 0


# -------------------------
# Admin: CaseFile (main)
# -------------------------

@admin.register(CaseFile)
class CaseFileAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "title",
        "status",
        "threat_level",
        "season_ref",
        "occurred_at",
        "location_main",
    )
    list_filter = ("status", "season_ref", "threat_level")
    search_fields = ("code", "title", "summary", "location_main")
    ordering = ("-occurred_at",)
    inlines = [EvidenceInline, WitnessInline, CaseEntityInline]

    actions = ["export_casefiles_csv", "export_casefiles_json", "export_casefile_pdf"]


    @admin.action(description="Export first selected CaseFile to PDF")
    def export_casefile_pdf(self, request, queryset):
        case = queryset.first()
        if not case:
            self.message_user(request, "Select at least one case file.")
            return

        pdf_bytes = build_casefile_pdf(case)
        response = HttpResponse(pdf_bytes, content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="{case.code}.pdf"'
        return response


    @admin.action(description="Export selected CaseFiles to CSV")
    def export_casefiles_csv(self, request, queryset):
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = 'attachment; filename="casefiles.csv"'

        writer = csv.writer(response)
        writer.writerow([
            "id",
            "code",
            "title",
            "status",
            "threat_level",
            "season_ref",
            "occurred_at",
            "location_main",
        ])

        for c in queryset:
            writer.writerow([
                c.id,
                c.code,
                c.title,
                c.status,
                c.threat_level,
                c.season_ref,
                c.occurred_at,
                c.location_main,
            ])

        return response

    @admin.action(description="Export selected CaseFiles to JSON (with tags + entities)")
    def export_casefiles_json(self, request, queryset):
        data = []

        for c in queryset.prefetch_related("tags").all():
            entities = []
            for ce in c.caseentity_set.select_related("entity").all():
                entities.append({
                    "name": ce.entity.name,
                    "type": ce.entity.entity_type,
                    "role": ce.role,
                })

            data.append({
                "id": c.id,
                "code": c.code,
                "title": c.title,
                "summary": c.summary,
                "status": c.status,
                "threat_level": c.threat_level,
                "season_ref": c.season_ref,
                "occurred_at": str(c.occurred_at),
                "location_main": c.location_main,
                "tags": [t.name for t in c.tags.all()],
                "entities": entities,
            })

        response = HttpResponse(
            json.dumps(data, indent=2, ensure_ascii=False),
            content_type="application/json",
        )
        response["Content-Disposition"] = 'attachment; filename="casefiles.json"'
        return response


# -------------------------
# Admin: Entity / Tag
# -------------------------

@admin.register(Entity)
class EntityAdmin(admin.ModelAdmin):
    list_display = ("name", "entity_type")
    list_filter = ("entity_type",)
    search_fields = ("name", "description")


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

