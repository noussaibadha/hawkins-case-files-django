from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render

from .stats import chart_casefiles_by_season, chart_casefiles_by_threat


@staff_member_required
def stats_dashboard(request):
    context = {
        "chart_season": chart_casefiles_by_season(),
        "chart_threat": chart_casefiles_by_threat(),
    }
    return render(request, "admin/stats_dashboard.html", context)
