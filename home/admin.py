from django.contrib import admin

# Register your models here.
from .models import  transfer, BlogModel, Profiles,Comment,Testimonies,test,Commentfortest,Commentfortra

admin.site.register(BlogModel)
admin.site.register(Profiles)
admin.site.register(transfer)
admin.site.register(Comment)

admin.site.register(test)
admin.site.register(Commentfortest)
admin.site.register(Commentfortra)

