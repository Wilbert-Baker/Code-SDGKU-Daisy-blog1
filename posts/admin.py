from django.contrib import admin
from .models import Post, Status

#Registor your model here.
admin.site.register(Post)
admin.site.register(Status)