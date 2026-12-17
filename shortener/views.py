from django.http import HttpResponse 
from django.shortcuts import redirect, render
from .models import ShortLink
from .forms import ShortLinkForm


def home_page(request):
    if request.method == "GET":
        urls = ShortLink.get_last_links()
        form = ShortLinkForm()
        return render(request, template_name="shortner/index.html", context={"page_title": "homepage" ,"urls": urls, "form": form})
    if request.method == "POST":
        form = ShortLinkForm(request.POST)
        if form.is_valid():
            link = form.save(commit=False)
            if request.user.is_authenticated:
                link.user = request.user
            link.save()
            return redirect("home_page")
        else:
            form = ShortLinkForm(request.POST)
            urls = ShortLink.get_last_links()
            return render(request, template_name="shortner/index.html", context={"page_title": "homepage" ,"urls": urls, "form": form})


def redirect_view(request, short_code: str):
    link = ShortLink.get_link(short_code)
    if not link:
        return redirect("home_page")
    ShortLink.update_count(short_code)
    return redirect(link.original_link, status_code=302)
    
