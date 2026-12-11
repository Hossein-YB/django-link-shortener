from django.db import models
from django.conf import settings
from shortener.helpers import create_link_code
from typing import List, Optional


SHORT_CODE_NUMBER = 8


class ShortLink(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    short_code = models.CharField(max_length=20, unique=True, blank=True)
    orginal_link = models.URLField(max_length=2048)
    click_count = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.short_code:
            short_code = create_link_code(SHORT_CODE_NUMBER)
            while ShortLink.objects.filter(short_code=short_code).exists():
                short_code = create_link_code(SHORT_CODE_NUMBER)
            self.short_code = short_code
        return super().save(*args, **kwargs)
        
        
    @classmethod
    def insert_link(cls, user: int, orginal_link: str) -> "ShortLink":
        if not orginal_link:
            raise ValueError("orginal_livk can not be empty")
        link = cls.objects.create(user=user, orginal_link=orginal_link,)
        return link

    @classmethod
    def get_last_links(cls) -> List["ShortLink"]:
        recent_links = cls.objects.all().order_by("-created_at")
        return recent_links


    def __str__(self,):
        return f"{self.short_code} -> {self.orginal_link}"