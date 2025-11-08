from django.db import models
from userauths.models import User
from froala_editor.fields import FroalaField
from .helpers import *


class Profiles(models.Model):
   user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)



class BlogModel(models.Model):
    title = models.CharField(max_length=1000)
    content = FroalaField()
    slug = models.SlugField(max_length=1000, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    image = models.ImageField(upload_to='blog')
    created_at = models.DateTimeField(auto_now_add=True)
    upload_to = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title


    def save(self, *args, **kwargs):
        self.slug = generate_slug(self.title)
        super(BlogModel, self).save(*args, **kwargs)

class transfer(models.Model):
    title = models.CharField(max_length=1000)
    content = FroalaField()
    slug = models.SlugField(max_length=1000, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    image = models.ImageField(upload_to='blog')
    created_at = models.DateTimeField(auto_now_add=True)
    upload_to = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title


    def save(self, *args, **kwargs):
        self.slug = generate_slug(self.title)
        super(transfer, self).save(*args, **kwargs)



        
class test(models.Model):
    title = models.CharField(max_length=1000)
    content = FroalaField()
    slug = models.SlugField(max_length=1000, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    image = models.ImageField(upload_to='test')
    created_at = models.DateTimeField(auto_now_add=True)
    upload_to = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title


    def save(self, *args, **kwargs):
        self.slug = generate_slug(self.title)
        super(test, self).save(*args, **kwargs)


class Testimonies(models.Model):
    title = models.CharField(max_length=1000)
    content = FroalaField()
    slug = models.SlugField(max_length=1000, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    image = models.ImageField(upload_to='test')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)  # identical to others

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.slug = generate_slug(self.title)
        super(Testimonies, self).save(*args, **kwargs) 
        



# Comment model
class Comment(models.Model):
    post = models.ForeignKey(
        'home.BlogModel',  # Use string reference to avoid import/order issues
        related_name='comments',
        on_delete=models.CASCADE
    )
    user = models.ForeignKey(
        'userauths.User',  # or settings.AUTH_USER_MODEL if you prefer
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )
    name = models.CharField(max_length=80, blank=True)  # for anonymous users
    email = models.EmailField(blank=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        who = self.user.username if self.user else (self.name or "Anonymous")
        return f"Comment by {who} on {self.post.title}"
        



 

class Commentfortra(models.Model):
    post = models.ForeignKey(
        'home.transfer',  # Use string reference to avoid import/order issues
        related_name='commentfortra',
        on_delete=models.CASCADE
    )
    user = models.ForeignKey(
        'userauths.User',  # or settings.AUTH_USER_MODEL if you prefer
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )
    name = models.CharField(max_length=80, blank=True)  # for anonymous users
    email = models.EmailField(blank=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        who = self.user.username if self.user else (self.name or "Anonymous")
        return f"Comment by {who} on {self.post.title}"







class Commentfortest(models.Model):
    post = models.ForeignKey(
        'home.test',  # Use string reference to avoid import/order issues
        related_name='commentfortest',
        on_delete=models.CASCADE
    )
    user = models.ForeignKey(
        'userauths.User',  # or settings.AUTH_USER_MODEL if you prefer
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )
    name = models.CharField(max_length=80, blank=True)  # for anonymous users
    email = models.EmailField(blank=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        who = self.user.username if self.user else (self.name or "Anonymous")
        return f"Comment by {who} on {self.post.title}"
