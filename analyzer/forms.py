from django import forms
from .models import ResumeAnalysis


class ResumeUploadForm(forms.ModelForm):
    """
    Form shown on the homepage: upload resume file + paste job description.
    """
    class Meta:
        model = ResumeAnalysis
        fields = ["resume_file", "job_description"]
        widgets = {
            "job_description": forms.Textarea(attrs={
                "rows": 8,
                "placeholder": "Paste the job description here...",
                "class": "form-control",
            }),
            "resume_file": forms.ClearableFileInput(attrs={
                "class": "form-control",
                "accept": ".pdf,.txt",
            }),
        }

    def clean_resume_file(self):
        file = self.cleaned_data["resume_file"]
        if not (file.name.lower().endswith(".pdf") or file.name.lower().endswith(".txt")):
            raise forms.ValidationError("Only PDF or TXT files are supported.")
        if file.size > 5 * 1024 * 1024:  # 5MB limit
            raise forms.ValidationError("File too large (max 5MB).")
        return file