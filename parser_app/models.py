from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=500, verbose_name="Name")
    url = models.URLField(max_length=1000, unique=True, verbose_name="Link")
    

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Post Drive2"
        verbose_name_plural = "Post Drive2"
        ordering = ['-id']