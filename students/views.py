from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from django.db.models import Count, Q
from .forms import StudentForm
from .models import Student


SORT_OPTIONS = {
    'newest': '-created_at',
    'oldest': 'created_at',
    'name': 'name',
}


@login_required
def student_list(request):
    students = Student.objects.all()

    q = request.GET.get('q', '').strip()
    course = request.GET.get('course', '')
    gender = request.GET.get('gender', '')
    status = request.GET.get('status', '')
    sort = request.GET.get('sort', 'newest')

    if q:
        students = students.filter(
            Q(name__icontains=q) | Q(email__icontains=q)
            | Q(phone__icontains=q) | Q(course__icontains=q)
        )
    if course in dict(Student.COURSE_CHOICES):
        students = students.filter(course=course)
    if gender in dict(Student.GENDER_CHOICES):
        students = students.filter(gender=gender)
    if status in dict(Student.STATUS_CHOICES):
        students = students.filter(status=status)

    students = students.order_by(SORT_OPTIONS.get(sort, '-created_at'))

    page_obj = Paginator(students, 8).get_page(request.GET.get('page'))

    # Keep search and filters in the Next/Previous links.
    params = request.GET.copy()
    params.pop('page', None)

    context = {
        'page_obj': page_obj,
        'courses': Student.COURSE_CHOICES,
        'genders': Student.GENDER_CHOICES,
        'statuses': Student.STATUS_CHOICES,
        'q': q, 'course': course, 'gender': gender, 'status': status, 'sort': sort,
        'querystring': params.urlencode(),
        'filters_active': any([q, course, gender, status]),
    }
    return render(request, 'students/student_list.html', context)

@login_required
def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html',
                  {'form': form, 'title': 'Add student'})


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})


@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html',
                  {'form': form, 'title': 'Edit student', 'student': student})


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted.')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})

def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


@login_required
def dashboard(request):
    context = {
        'total_students': Student.objects.count(),
        'active_students': Student.objects.filter(status='active').count(),
        'course_count': Student.objects.values('course').distinct().count(),
        'recent_students': Student.objects.all()[:5],
        'course_summary': (Student.objects.values('course')
                           .annotate(total=Count('id'))
                           .order_by('-total')),
    }
    return render(request, 'dashboard.html', context)