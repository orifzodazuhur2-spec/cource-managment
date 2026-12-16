from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Category
from django.db.models import Count,Avg,Min,Max


def course_list(request):
    categories = Category.objects.all()
    courses = Course.objects.all()
    q = request.GET.get('q', '').strip()
    if q:
        courses = courses.filter(name__icontains=q)

    category = request.GET.get('category_id', '')
    if category.isdigit():
        category = int(category)
        courses = courses.filter(category__id=category)

    from_price = request.GET.get('from_price')
    if from_price:
        courses = courses.filter(price__gte=from_price)

    to_price = request.GET.get('to_price')
    if to_price:
        courses = courses.filter(price__lte=to_price)

    order = request.GET.get('order')
    if order == 'price':
        courses = courses.order_by('-price')
    elif order == 'name':
        courses = courses.order_by('name')

    return render(request, 'course/course_list.html', {
        'courses': courses,
        'categories': categories,
        'selected_category': category,
        'q': q,
        'from_price': from_price,
        'to_price': to_price,
        'order': order,
    })

def course_create(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        Course.objects.create(
            name=request.POST.get('name'),
            price=request.POST.get('price'),
            category_id=request.POST.get('category_id'),
            photo=request.FILES.get('photo'),
        )
        return redirect('course_list')

    return render(request, 'course/course_create.html', {'categories': categories})


def course_update(request, pk):
    categories = Category.objects.all()
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.name = request.POST.get('name')
        course.price = request.POST.get('price')
        course.category_id = request.POST.get('category_id')
        if request.FILES.get('photo'):
            course.photo = request.FILES.get('photo')
        course.save()
        return redirect('course_list')

    return render(request, 'course/course_update.html', {'categories': categories, 'course': course})


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.delete()
        return redirect('course_list')

    return redirect('course_list')


def statistics(request):
    result = Course.objects.aggregate(
        total = Count('id'),
        max_price = Max('price'),
        min_price = Min('price')
    )

    return render(request, 'course/statistics.html', {'result':result})