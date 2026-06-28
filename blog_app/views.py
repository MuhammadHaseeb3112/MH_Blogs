from django.shortcuts import render  ,redirect, get_object_or_404, HttpResponse
from django.contrib.auth.decorators import  login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth, messages
from .models import Blogs, Category, Comment
from django.db.models import Q
from .forms import RegistrationForm,BlogsForm
from django.utils.text import slugify

# Create your views here.

def home(request):
    categories = Category.objects.all()
    featured_post = Blogs.objects.filter(is_featured = True, status = 'published')
    posts = Blogs.objects.filter(is_featured = False, status = 'published')

    context = {
       'categories': categories,
       'featured_post' : featured_post,
       'posts' : posts
    }
    return render(request, 'home.html', context)


def post_by_category(request, category_id):
    posts = Blogs.objects.filter(status= 'published', category = category_id)
    try:
      category = Category.objects.get(pk = category_id)
    except:
      return redirect('home')
    
    # category = get_object_or_404(Category, pk = category_id)
    context = {
        'posts' : posts,
        'category' : category
    }
    return render (request , 'post_by_category.html', context)

def blogs(request, slug):
    single_post = get_object_or_404(Blogs, slug = slug, status = 'published')

    # Comment logic
    if request.method == "POST":
        comment = Comment ()
        comment.user = request.user
        comment.blog = single_post
        comment.comment =  request.POST['comment']
        comment.save()
        return redirect(request.path_info)

    comments = Comment.objects.filter(blog = single_post)
    comment_count = comments.count()
    context = {
      'single_post' : single_post,
      'comments' : comments,
      'comment_count' : comment_count,
    }
    return render(request, 'blogs.html',context)


def search(request):
   keyword = request.GET.get('keyword')
   blogs = Blogs.objects.filter(Q(title__icontains = keyword) | Q(short_description__icontains = keyword) | Q(blog_body__icontains = keyword), status = 'published')
   # print(blogs)
   context = {
      'blogs' : blogs,
      'keyword': keyword
   }
   return render(request, 'search.html', context)
   

def register(request):
   if request.method == "POST":
      form = RegistrationForm(request.POST)
      # print(form)
      if form.is_valid():
            user = form.save()
            auth.login(request, user)
            return redirect ('home')

   else:
      form = RegistrationForm()
   context = {
      'form' : form
   }
   return render (request, 'register.html', context)


def login(request):
    # Redirect if user is already authenticated
    if request.user.is_authenticated:
        return redirect('home')  # Or 'dashboard' or any other URL name

    if request.method == "POST":
        form = AuthenticationForm(request, data = request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = auth.authenticate(username=username, password=password)
            if user is not None:
                auth.login(request, user)
                return redirect('home')  # Redirect after successful login
    else:
        form = AuthenticationForm()

    context = {
        'form': form
    }
    return render(request, 'login.html', context)

def logout(request):
   auth.logout(request)
   return redirect('home')


@login_required (login_url='login')
def create_blog(request):
    if request.method == 'POST':
        form = BlogsForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            if not blog.slug:
                blog.slug = slugify(blog.title)
            blog.save()
            messages.success(request, "Blog created successfully!")
            return redirect('createblog')

    else:
        form = BlogsForm()

    context = {
        'form': form
    }
    return render(request, 'createblog.html', context)



@login_required (login_url='login')
def view_blog(request):
    categories = Category.objects.all()
    featured_post = Blogs.objects.filter(author=request.user, is_featured = True, status = 'published')
    posts = Blogs.objects.filter(author=request.user, is_featured = False, status = 'published')

    context = {
       'categories': categories,
       'featured_post' : featured_post,
       'posts' : posts
    }
    return render(request, 'viewblog.html', context)

