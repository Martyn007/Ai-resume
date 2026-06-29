from django.db import models


class ResumeAnalysis(models.Model):
    """
    Stores each resume analysis: the uploaded file, the job description
    pasted in by the user, and the resulting scores/skills.
    """
    resume_file = models.FileField(upload_to="resumes/")
    job_description = models.TextField()

    overall_text_similarity = models.FloatField(default=0)
    skill_match_percentage = models.FloatField(default=0)
    final_score = models.FloatField(default=0)
    verdict = models.CharField(max_length=100, blank=True)

    matched_skills = models.TextField(blank=True)
    missing_skills = models.TextField(blank=True)
    extra_skills = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis #{self.id} - {self.final_score}% - {self.created_at:%Y-%m-%d %H:%M}"

    @property
    def matched_skills_list(self):
        return [s.strip() for s in self.matched_skills.split(",") if s.strip()]

    @property
    def missing_skills_list(self):
        return [s.strip() for s in self.missing_skills.split(",") if s.strip()]

    @property
    def extra_skills_list(self):
        return [s.strip() for s in self.extra_skills.split(",") if s.strip()]

    class Meta:
        ordering = ["-created_at"]