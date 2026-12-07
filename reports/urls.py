
from django.urls import path

from . import views


urlpatterns = [
    path(
        "",
        views.report_home,
        name="reports_home",
    ),
    path(
        "generate/",
        views.generate_report_view,
        name="generate_report",
    ),
    path(
        "download/",
        views.download_report,
        name="download_report",
    ),
    path(
        "history/",
        views.analysis_history,
        name="analysis_history",
    ),
    path(
        "analysis/<int:record_id>/file/<str:file_kind>/",
        views.analysis_file,
        name="analysis_file",
    ),
    path(
        "analysis/<int:record_id>/",
        views.analysis_detail,
        name="analysis_detail",
    ),
    
    # path(
    # "analysis/<int:record_id>/",
    # views.analysis_detail,
    # name="analysis_detail",
# ),
]


