from django.urls import path


from .views import *
from candyApp import candy
from home.views import blog_detail

app_name = "home"
urlpatterns = [
  *candy.path("", home, name="home"),

     *candy.path("test/", test_list, name="test"),

     *candy.path("transfer/", transfers, name="transfers"),
       path('blog-details/<slug:slug>/', blog_details, name='blog_details'),
    
     *candy.path('testimony_detail/<slug>', testimony_detail, name="testimony_detail"),
         *candy.path('blog-detail/<slug>', blog_detail, name="blog_detail"),
    

    path('tests/', test_page, name='test_page'),
    path("login/", login_view, name="login_view"),
    path("register/", register_view, name="register_view"),
    path("add-blog/", add_blog, name="add_blog"),
    path("see-blog/", see_blog, name="see_blog"),
    path("blog-delete/<id>", blog_delete, name="blog_delete"),
    path("blog-update/<slug>/", blog_update, name="blog_update"),
    path("logout-view/", logout_view, name="logout_view"),
     

      
    path("effoy1/", effoy1_view, name="effoy1"),
     path("effoy2/", effoy2_view, name="effoy2"),
      path("effoy3/", effoy3_view, name="effoy3"),
     path("effoy4/", effoy4_view, name="effoy4"),
    path("effoy5/", effoy5_view, name="effoy5"),
    path("effoy6/", effoy6_view, name="effoy6"),
    path("effoy7/", effoy7_view, name="effoy7"),
    path("effoy8/", effoy8_view, name="effoy8"),
   path("effoy9/", effoy9_view, name="effoy9"),
    path("effoy10/", effoy10_view, name="effoy10"),



    
    path("mamaye1/", mamaye1_view, name="mamaye1"),
     path("mamaye2/", mamaye2_view, name="mamaye2"),
      path("mamaye3/", mamaye3_view, name="mamaye3"),
     path("mamaye4/", mamaye4_view, name="mamaye4"),
    path("mamaye5/", mamaye5_view, name="mamaye5"),
    path("mamaye6/", mamaye6_view, name="mamaye6"),
    path("mamaye7/", mamaye7_view, name="mamaye7"),
    path("mamaye8/", mamaye8_view, name="mamaye8"),
   path("mamaye9/", mamaye9_view, name="mamaye9"),
    path("mamaye10/", mamaye10_view, name="mamaye10"),



    
    path("bruk1/", bruk1_view, name="bruk1"),
     path("bruk2/", bruk2_view, name="bruk2"),
      path("bruk3/", bruk3_view, name="bruk3"),
     path("bruk4/", bruk4_view, name="bruk4"),
    path("bruk5/", bruk5_view, name="bruk5"),
    path("bruk6/", bruk6_view, name="bruk6"),
    path("bruk7/", bruk7_view, name="bruk7"),
    path("bruk8/", bruk8_view, name="bruk8"),
   path("bruk9/", bruk9_view, name="bruk9"),
    path("bruk10/", bruk10_view, name="bruk10"),
    path("verify/<token>/", verify, name="verify")



]
