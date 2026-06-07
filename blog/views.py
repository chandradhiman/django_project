from django.shortcuts import render
from django.http import HttpResponse
from .models import Post
# Create your views here.
#def home(request):
    #return render(request, 'home.html')

def home(request):
    #return HttpResponse("Hello, from my first Django view!")
    #return render(request, 'home.html')
    posts = Post.objects.all()

    output = ""

    for post in posts:
        output += f"""
        <h2>{post.title}</h2>
        <p>{post.content}</p>
        <p>Author: {post.author}</p>"""
    #return HttpResponse(output)
    return render(request, 'home.html', {'posts': posts})