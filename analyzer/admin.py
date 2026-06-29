from django.contrib import admin
from .models import ResumeAnalysis


@admin.register(ResumeAnalysis)
class ResumeAnalysisAdmin(admin.ModelAdmin):
    list_display = ("id", "final_score", "verdict", "created_at")
    list_filter = ("verdict",)
    readonly_fields = (
        "overall_text_similarity", "skill_match_percentage",
        "final_score", "verdict", "matched_skills",
        "missing_skills", "extra_skills", "created_at",
    )