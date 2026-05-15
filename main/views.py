from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpRequest
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *

def home(request):
    foods = Food.objects.all().order_by('-created_at')
    categories = Category.objects.all()
    
    sort = request.GET.get('sort')
    if sort == 'arzon':
        foods = foods.order_by('price')

    elif sort == 'qimmat':
        foods = foods.order_by('-price')

    for food in foods:
        result = FoodMark.objects.filter(food=food).exists()
        if result:
            food.liked = True

    context = {
        'foods':foods,
        'categories':categories
    }

    return render(request,'index.html',context)

def detail_food(request,id:int):
    food = get_object_or_404(Food,id=id)
    form = CommentForm()
    comments = Comment.objects.filter(food=food)


    return render(request,'detail_food.html',{'food':food,'form':form,'comments':comments})

def filter_by_category(request,id):
    categories = Category.objects.all()
    foods = Food.objects.filter(category_id=id)
    for food in foods:
        result = FoodMark.objects.filter(food=food).exists()
        if result:
            food.liked = True
    context = {
        'foods':foods,
        'categories':categories
    }

    return render(request,'index.html',context)

@login_required(login_url='home')
def add_foodmark(request,food_id):
    food = get_object_or_404(Food,id=food_id)
    foodmark,created = FoodMark.objects.get_or_create(food=food,user=request.user)


    if not created:
        foodmark.delete()

    return redirect('home')

@login_required(login_url='home')
def add_comment(request: HttpRequest, food_id):

    food = get_object_or_404(Food, id=food_id)

    if request.method == 'POST':
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.food = food
            comment.save()
        else:
            print(form.errors)
    return redirect('detail', food_id)

@login_required(login_url='home')
def update_comment(request:HttpRequest, comment_id:int):
    comment = get_object_or_404(Comment,id=comment_id)
    if not comment.user == request.user:
        return redirect('home')
    
    if request.method == 'POST':
        form = CommentForm(request.POST,instance=comment)

        if form.is_valid():
            form.save()
            return redirect('detail',id=comment.food.id)

    else:
        form = CommentForm(instance=comment)

    return render(request,'update.html',{'form':form})

@login_required(login_url='home')
def delete_comment(request:HttpRequest,comment_id:int):
    comment = get_object_or_404(Comment,id=comment_id)

    if comment.user == request.user or request.user.is_superuser:
        comment.delete()

    return redirect('home')

@login_required(login_url='home')
def liked_foods(request):
    foods = FoodMark.objects.filter(user=request.user)
    categories = Category.objects.all()

    context = {
        'foods':foods,
        'categories':categories
    }

    return render(request,'liked.html',context)

@login_required(login_url='home')
def add_reservation(request:HttpRequest):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            res = form.save(commit=False)
            res.user = request.user
            res.save()
            return redirect('home')
    else:
        form = ReservationForm()

    context = {
        'form':form
    }

    return render(request,'add_reservation.html',context)