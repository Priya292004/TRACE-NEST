from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods
from .forms import LostItemReportForm
from .models import LostItemReport


@login_required
def dashboard(request):
    reports = LostItemReport.objects.filter(owner=request.user).select_related("category")
    return render(request, "lostitems/dashboard.html", {"reports": reports})


@login_required
@require_http_methods(["GET", "POST"])
def create_lost_report(request):
    if request.method == "POST":
        form = LostItemReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.owner = request.user
            report.save()
            messages.success(
                request,
                f"Your lost-item report was submitted. Reference: {report.reference}"
            )
            return redirect("lost_item_detail", pk=report.pk)
    else:
        form = LostItemReportForm()

    return render(
        request,
        "lostitems/report_form.html",
        {"form": form, "page_title": "Report a Lost Item", "button_text": "Submit report"},
    )


@login_required
def lost_item_detail(request, pk):
    report = get_object_or_404(
        LostItemReport.objects.select_related("category"), pk=pk, owner=request.user
    )
    return render(request, "lostitems/report_detail.html", {"report": report})


@login_required
@require_http_methods(["GET", "POST"])
def edit_lost_report(request, pk):
    report = get_object_or_404(LostItemReport, pk=pk, owner=request.user)

    if not report.is_editable:
        messages.error(request, "This report can no longer be edited because it is not active.")
        return redirect("lost_item_detail", pk=report.pk)

    if request.method == "POST":
        form = LostItemReportForm(request.POST, request.FILES, instance=report)
        if form.is_valid():
            form.save()
            messages.success(request, "Your lost-item report was updated.")
            return redirect("lost_item_detail", pk=report.pk)
    else:
        form = LostItemReportForm(instance=report)

    return render(
        request,
        "lostitems/report_form.html",
        {"form": form, "page_title": "Update Lost Item Report", "button_text": "Save changes"},
    )
