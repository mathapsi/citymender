from django.shortcuts import render

def report_issue(request):
    return render(request, 'reports/report_issue.html')