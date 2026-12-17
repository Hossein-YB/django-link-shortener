from django.db import models
from django.conf import settings
from shortener.helpers import create_link_code
from typing import List, Optional


SHORT_CODE_NUMBER = 8


class ShortLink(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    short_code = models.CharField(max_length=20, unique=True, blank=True)
    original_link = models.URLField(max_length=2048)
    click_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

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
    def insert_link(cls, user: int, original_link: str) -> "ShortLink":
        if not original_link:
            raise ValueError("orginal_livk can not be empty")
        link = cls.objects.create(user=user, original_link=original_link,)
        return link

    @classmethod
    def get_last_links(cls, limit: int = 5, is_active=True) -> List["ShortLink"]:
        recent_links = cls.objects.filter(is_active=is_active).all().order_by("-created_at")
        return recent_links[:limit]

    @classmethod
    def delete_link(cls, short_code: str) -> bool:
        try:
            link = cls.objects.get(short_code=short_code)
            link.is_active = False
            link.save()
            return True
        except cls.DoesNotExist:
            return False
        
    @classmethod
    def get_link(cls, short_code: str, is_active=True) -> Optional["ShortLink"]:
        try:
            link = cls.objects.get(short_code=short_code, is_active=is_active)
            return link
        except cls.DoesNotExist:
            return None

    @classmethod
    def update_count(cls, short_code):
        cls.objects.filter(short_code=short_code).update(click_count=models.F("click_count") + 1)
        
    def __str__(self,):
        return f"{self.short_code} -> {self.original_link}"
