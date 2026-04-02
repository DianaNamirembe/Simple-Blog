from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Category

# Create your views here.
# 1. VIEW ALL POSTS (Homepage)
def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    categories = Category.objects.all()
    
    return render(request, 'blog/index.html', {
        'posts': posts, 
        'categories': categories
    })

# 2. FILTER BY CATEGORY
def category_posts(request, category_id):
    
    category = get_object_or_404(Category, id=category_id)
    
    posts = Post.objects.filter(category=category)
    categories = Category.objects.all()
    
    return render(request, 'blog/index.html', {
        'posts': posts, 
        'categories': categories, 
        'selected_category': category
    })

# 3. ADD NEW POST 
def post_create(request):
    if request.method == "POST":
        
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        
        
        category = Category.objects.get(id=category_id)
        
        # Save the new post to the database
        Post.objects.create(
            title=title, 
            content=content, 
            category=category
        )
       
        return redirect('post_list')
        
    
    categories = Category.objects.all()
    return render(request, 'blog/add.html', {'categories': categories})

# 4. EDIT POST 
def post_edit(request, pk):
    
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == "POST":
       
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        cat_id = request.POST.get('category')
        post.category = Category.objects.get(id=cat_id)
        
        # Save the changes
        post.save()
        return redirect('post_list')

    
    categories = Category.objects.all()
    return render(request, 'blog/edit.html', {
        'post': post, 
        'categories': categories
    })

# 5. DELETE POST
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    return redirect('post_list')
