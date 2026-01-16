import io
import base64
import matplotlib
matplotlib.use("Agg")  # important en serveur
import matplotlib.pyplot as plt

from django.db.models import Count
from .models import CaseFile


def _fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight")
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")


def chart_casefiles_by_season():
    qs = CaseFile.objects.values("season_ref").annotate(total=Count("id")).order_by("season_ref")
    labels = [row["season_ref"] for row in qs]
    values = [row["total"] for row in qs]

    fig = plt.figure()
    plt.bar(labels, values)
    plt.title("CaseFiles by Season")
    plt.xlabel("Season")
    plt.ylabel("Count")

    return _fig_to_base64(fig)


def chart_casefiles_by_threat():
    qs = CaseFile.objects.values("threat_level").annotate(total=Count("id")).order_by("threat_level")
    labels = [str(row["threat_level"]) for row in qs]
    values = [row["total"] for row in qs]

    fig = plt.figure()
    plt.bar(labels, values)
    plt.title("CaseFiles by Threat Level")
    plt.xlabel("Threat Level")
    plt.ylabel("Count")

    return _fig_to_base64(fig)
