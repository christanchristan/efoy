from django.shortcuts import render, redirect

# Create your views here.


from django.contrib.auth import logout
from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from regex import E
from requests import session
from django.db.models import Count, Q
from taggit.models import Tag
from core.models import Product, Category, Vendor, CartOrder, CartOrderProducts, ProductImages, ProductReview, wishlist_model, Address
from userauths.models import ContactUs, Profile
from core.forms import ProductReviewForm
from django.template.loader import render_to_string
from django.contrib import messages
from home.models import Profiles, BlogModel, transfer,Commentfortra
from .models import BlogModel, Comment,Commentfortest
from django.urls import reverse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from paypal.standard.forms import PayPalPaymentsForm
from django.contrib.auth.decorators import login_required

import calendar
from django.db.models import Count, Avg
from django.db.models.functions import ExtractMonth
from django.core import serializers
from django.contrib.auth import login, authenticate, logout
from .models import test

from django.shortcuts import redirect, render

from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.conf import settings
from candyApp import candy
from django.shortcuts import render
from .models import test
from . import views

def effoy1_view(request):
  return  candy.render(request, 'effoy/effoy1.html')

def effoy2_view(request):
    return candy.render(request, 'effoy/effoy2.html')
def effoy3_view(request):
    return candy.render(request, 'effoy/effoy3.html')
def effoy4_view(request):
    return candy.render(request, 'effoy/effoy4.html')
def effoy5_view(request):
    return candy.render(request, 'effoy/effoy5.html')
def effoy6_view(request):
    return candy.render(request, 'effoy/effoy6.html')
def effoy7_view(request):
    return candy.render(request, 'effoy/effoy7.html')
def effoy8_view(request):
    return candy.render(request, 'effoy/effoy8.html')
def effoy9_view(request):
    return candy.render(request, 'effoy/effoy9.html')
def effoy10_view(request):
    return candy.render(request, 'effoy/effoy10.html')
def effoy11_view(request):
    return candy.render(request, 'effoy/effoy11.html')







def mamaye1_view(request):
  return  candy.render(request, 'mamaye/mamaye1.html')

def mamaye2_view(request):
    return candy.render(request, 'mamaye/mamaye2.html')
def mamaye3_view(request):
    return candy.render(request, 'mamaye/mamaye3.html')
def mamaye4_view(request):
    return candy.render(request, 'mamaye/mamaye4.html')
def mamaye5_view(request):
    return candy.render(request, 'mamaye/mamaye5.html')
def mamaye6_view(request):
    return candy.render(request, 'mamaye/mamaye6.html')
def mamaye7_view(request):
    return candy.render(request, 'mamaye/mamaye7.html')
def mamaye8_view(request):
    return candy.render(request, 'mamaye/mamaye8.html')
def mamaye9_view(request):
    return candy.render(request, 'mamaye/mamaye9.html')
def mamaye10_view(request):
    return candy.render(request, 'mamaye/mamaye10.html')
def mamaye11_view(request):
    return candy.render(request, 'mamaye/mamaye11.html')



def bruk1_view(request):
  return  candy.render(request, 'bruk/bruk1.html')

def bruk2_view(request):
    return candy.render(request, 'bruk/bruk2.html')
def bruk3_view(request):
    return candy.render(request, 'bruk/bruk3.html')
def bruk4_view(request):
    return candy.render(request, 'bruk/bruk4.html')
def bruk5_view(request):
    return candy.render(request, 'bruk/bruk5.html')
def bruk6_view(request):
    return candy.render(request, 'bruk/bruk6.html')
def bruk7_view(request):
    return candy.render(request, 'bruk/bruk7.html')
def bruk8_view(request):
    return candy.render(request, 'bruk/bruk8.html')
def bruk9_view(request):
    return candy.render(request, 'bruk/bruk9.html')
def bruk10_view(request):
    return candy.render(request, 'bruk/bruk10.html')
def bruk11_view(request):
    return candy.render(request, 'bruk/bruk11.html')


from django.shortcuts import render, get_object_or_404
from .models import BlogModel, Comment
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import BlogModel, Comment



def logout_view(request):
    logout(request)
    return redirect('/')


def transfers(request):
    # Annotate each transfer object with the number of comments
    blogs = transfer.objects.annotate(
        comment_count=Count('commentfortra')  # 'commentfortra' is the related_name in Commentfortra model
    )

    context = {
        'blogs': blogs
    }
    return candy.render(request, 'transfer.html', context)


def home(request):
    # Annotate each blog with the number of comments and order by newest first
    blogs = BlogModel.objects.annotate(
        comment_count=Count('comments')  # 'comments' is the related_name in Comment model
    ).order_by('-created_at')  # <- newest posts first

    context = {
        'blogs': blogs
    }

    return candy.render(request, 'home.html', context)


def test_list(request):
    testss = test.objects.annotate(
        comment_count=Count('commentfortest')  # counts all comments (approved + unapproved)
    )

    context = {
        'test': testss
    }
    return candy.render(request, 'test.html', context)



def transfer_list(request):
    tras = test.objects.annotate(
        comment_count=Count('commentfortra')  # counts all comments (approved + unapproved)
    )

    context = {
        'tra': tras
    }
    return render(request, 'transfer.html', context)


def transfers(request):
    blogs = transfer.objects.annotate(
        comment_count=Count('commentfortra', filter=Q(commentfortra__approved=True))
    )
    context = {'blogs': blogs}
    return candy.render(request, 'transfer.html', context)



def test_page(request):  # view renamed
    testimonies = test.objects.all()  # model accessed correctly
    context = {'test': testimonies}
    return candy.render(request, 'test.html', context)


def login_view(request):
    return render(request, 'login.html')


def blog_details(request, slug):
    # Get the transfer object (blog)
    blog_obj = get_object_or_404(transfer, slug=slug)

    # Get approved comments for this blog
    comments = Commentfortra.objects.filter(post=blog_obj, approved=True).order_by('-created_at') 

    # Handle comment form submission
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        content = request.POST.get("content", "").strip()

        if name and email and content:
            Commentfortra.objects.create(
                post=blog_obj,
                name=name,
                email=email,
                content=content,
                approved=True  # auto-approve for now
            )
            return redirect('home:blog_details', slug=slug)

    context = {
        'blog_obj': blog_obj,
        'comments': comments,
    
    }

    return candy.render(request, 'blog_details.html', context)



def blog_detail(request, slug):

    
    blog_obj = get_object_or_404(BlogModel, slug=slug)
    comments = Comment.objects.filter(post=blog_obj, approved=True).order_by('-created_at')

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        content = request.POST.get("content", "").strip()

        if not content:
            messages.error(request, "Comment cannot be empty.")
            return redirect("home:blog_detail", slug=slug)

        try:
            Comment.objects.create(
                post=blog_obj,
                name=name or "Anonymous",
                email=email,
                content=content,
                approved=True
            ) 
            
           
        except Exception as e: 
            messages.error(request, f"Failed to post comment: {str(e)}")

        return redirect("home:blog_detail", slug=slug)
    
    

    return candy.render(request, "blog_detail.html", {
        "blog_obj": blog_obj,
        "comments": comments
        
    })

 



def testimony_detail(request, slug):
    test_obj = get_object_or_404(test, slug=slug)
    comments = Commentfortest.objects.filter(post=test_obj, approved=True).order_by('-created_at')

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        content = request.POST.get("content", "").strip()

        if not content:
            messages.error(request, "Comment cannot be empty.")
            return redirect("testimony_detail", slug=slug)

        try:
            Commentfortest.objects.create(
                post=test_obj,
                name=name or "Anonymous",
                email=email,
                content=content,
                approved=True
            ) 
            
          
        except Exception as e: 
            messages.error(request, f"Failed to post comment: {str(e)}")

      
        return redirect("home:testimony_detail", slug=slug)

    return candy.render(request, "testimony_detail.html", {
        "testimony": test_obj,
        "comments": comments
    })











    
def see_blog(request):
    context = {}

    try:
        blog_objs = BlogModel.objects.filter(user=request.user)
        context['blog_objs'] = blog_objs
    except Exception as e:
        print(e)

    print(context)
    return render(request, 'see_blog.html', context)


def add_blog(request):
    context = {'form': BlogForm}
    try:
        if request.method == 'POST':
            form = BlogForm(request.POST)
            print(request.FILES)
            image = request.FILES.get('image', '')
            title = request.POST.get('title')
            user = request.user

            if form.is_valid():
                print('Valid')
                content = form.cleaned_data['content']

            blog_obj = BlogModel.objects.create(
                user=user, title=title,
                content=content, image=image
            )
            print(blog_obj)
            return redirect('/add-blog/')
    except Exception as e:
        print(e)

    return render(request, 'add_blog.html', context)


def blog_update(request, slug):
    context = {}
    try:

        blog_obj = BlogModel.objects.get(slug=slug)

        if blog_obj.user != request.user:
            return redirect('/')

        initial_dict = {'content': blog_obj.content}
        form = BlogForm(initial=initial_dict)
        if request.method == 'POST':
            form = BlogForm(request.POST)
            print(request.FILES)
            image = request.FILES['image']
            title = request.POST.get('title')
            user = request.user

            if form.is_valid():
                content = form.cleaned_data['content']

            blog_obj = BlogModel.objects.create(
                user=user, title=title,
                content=content, image=image
            )

        context['blog_obj'] = blog_obj
        context['form'] = form
    except Exception as e:
        print(e)

    return render(request, 'update_blog.html', context)


def blog_delete(request, id):
    try:
        blog_obj = BlogModel.objects.get(id=id)

        if blog_obj.user == request.user:
            blog_obj.delete()

    except Exception as e:
        print(e)

    return redirect('/see-blog/')


def register_view(request):
    return render(request, 'register.html')


def verify(request, token):
    try:
        profile_obj = Profile.objects.filter(token=token).first()

        if profile_obj:
            profile_obj.is_verified = True
            profile_obj.save()
        return redirect('/login/')

    except Exception as e:
        print(e)

    return redirect('/')
