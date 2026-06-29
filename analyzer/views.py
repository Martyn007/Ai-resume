from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ResumeUploadForm
from .models import ResumeAnalysis
from .nlp_engine import analyze_resume


@login_required
def home(request):
    if request.method == "POST":
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            analysis = form.save(commit=False)

            report = analyze_resume(
                resume_file_obj=request.FILES["resume_file"],
                job_text=form.cleaned_data["job_description"],
            )

            analysis.overall_text_similarity = report["overall_text_similarity"]
            analysis.skill_match_percentage = report["skill_match_percentage"]
            analysis.final_score = report["final_score"]
            analysis.verdict = report["verdict"]
            analysis.matched_skills = ", ".join(report["matched_skills"])
            analysis.missing_skills = ", ".join(report["missing_skills"])
            analysis.extra_skills = ", ".join(report["extra_skills"])
            analysis.save()

            return redirect("report", pk=analysis.pk)
    else:
        form = ResumeUploadForm()

    return render(request, "analyzer/home.html", {"form": form})


@login_required
def report(request, pk):
    analysis = get_object_or_404(ResumeAnalysis, pk=pk)
    return render(request, "analyzer/report.html", {"analysis": analysis})


@login_required
def history(request):
    analyses = ResumeAnalysis.objects.all()[:20]
    return render(request, "analyzer/history.html", {"analyses": analyses})


def faq(request):
    return render(request, "analyzer/faq.html")