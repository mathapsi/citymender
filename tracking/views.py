from django.shortcuts import render

def track_reports(request):
    return render(request, 'tracking/track_reports.html')