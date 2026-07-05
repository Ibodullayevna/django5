from django.shortcuts import render , get_object_or_404

from .models import Post
# Create your views here.

def post_list(request):
    posts = Post.objects.all()
    context = {
        'posts': posts
    }
    return render(request,'blog/post_list.html',context)



def post_detail(request,uuid):
    post = get_object_or_404(Post,id=uuid)

    context = {
        'post':post
    }

    return render(request,'blog/post_detail.html',context)