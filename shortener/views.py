from django.http import HttpResponse
from django.shortcuts import render
from .models import ShortLink


def home_page(requsets):
    if requsets.method == "GET":
        t = ShortLink.get_last_links()
        x = ""
        for i in t[:5]:
            x += f"<br>{i.short_code}"
            x += f"<br>{i.orginal_link}"
            x += f"<br>{i.click_count}"
            x += f"<br>{i.created_at}<br><br>"
        return HttpResponse(x)
    if requsets.method == "POST":
        return HttpResponse()
    