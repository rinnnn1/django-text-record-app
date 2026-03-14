from django.shortcuts import render
from django.http import HttpResponse
from .models import TextRecord

def add_record(request):
    if 'text' in request.GET:
        text = request.GET['text']
        TextRecord.objects.create(text=text)
        return HttpResponse(f'Record Added: {text}')
    return render(request, 'add_form.html')

def show_records(request):
    records = TextRecord.objects.all()
    output = ""
    for r in records:
        output += r.text + "<br>"
    return HttpResponse(output)