from django.db import models
from core.settings import AUTH_USER_MODEL
from shortener.helpers import create_link_code
    


class LinksTBL(models.Model):
    user = models.ForeignKey(AUTH_USER_MODEL, on_delete=models.CASCADE)
    short_code = models.CharField(max_length=20, unique=True)
    orginal_link = models.TextField()
    click_count = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def insert_link(self, user: int, orginal_link: str) -> "LinksTBL":
        short_code = create_link_code(16)
        while True:
            try:
                s = self.objects.get(short_code=short_code)
                if s:
                    short_code = create_link_code(16)
            except self.DoesNotExist:
                pass

        link = self.objects.create(user==user, short_code=short_code, orginal_link=orginal_link,)
        return link

