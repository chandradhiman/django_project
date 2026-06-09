from xml.etree.ElementTree import Comment

from django.shortcuts import render
from django.shortcuts import redirect 
from .models import Post, Comment
from .forms import PostForm

def home(request):
    posts = Post.objects.all()

    search_query = request.GET.get('q')

    if search_query:
        posts = Post.objects.filter(
            title__icontains=search_query
        )

    categories = Post.objects.values_list(
        'category',
        flat=True
    ).distinct()

    return render(
        request,
        'home.html',
        {
            'posts': posts,
            'categories': categories
        }
    )
def post_detail(request, post_id):
    post = Post.objects.get(id=post_id)

    comments = Comment.objects.filter(post=post)

    return render(
        request,
        'post_detail.html',
        {
            'post': post,
            'comments': comments
        }
    )

def category_posts(request, category_name):
    posts = Post.objects.filter(category=category_name)

    categories = Post.objects.values_list(
        'category',
        flat=True
    ).distinct()

    return render(
        request,
        'home.html',
        {
            'posts': posts,
            'categories': categories
        }
    )
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = PostForm()

    return render(
        request, 'create_post.html', {'form': form}
        )
