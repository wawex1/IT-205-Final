from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Subject
from .forms import SubjectForm, EnrollStudentForm
from students.models import Student
from grades.models import GradeRecord
from django.db.models import Q
from django.core.paginator import Paginator

@login_required
def subject_list(request):
    query = request.GET.get('q')
    subjects = Subject.objects.all()
    if query:
        subjects = subjects.filter(Q(name__icontains=query) | Q(code__icontains=query) | Q(department__icontains=query))
    paginator = Paginator(subjects, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'subjects/subject_list.html', {'page_obj': page_obj, 'query': query})

@login_required
def subject_detail(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    enrolled_students = GradeRecord.objects.filter(subject=subject).select_related('student')
    
    # Handle student search and enrollment
    search_query = request.GET.get('search_student', '')
    available_students = Student.objects.all()
    
    # Exclude already enrolled students
    already_enrolled_ids = enrolled_students.values_list('student_id', flat=True)
    available_students = available_students.exclude(id__in=already_enrolled_ids)
    
    if search_query:
        available_students = available_students.filter(
            Q(first_name__icontains=search_query) | 
            Q(last_name__icontains=search_query) | 
            Q(email__icontains=search_query)
        )
    
    if request.method == 'POST' and 'enroll_student' in request.POST:
        student_id = request.POST.get('student_id')
        if student_id:
            student = get_object_or_404(Student, pk=student_id)
            # Check if already enrolled
            if not GradeRecord.objects.filter(subject=subject, student=student).exists():
                GradeRecord.objects.create(subject=subject, student=student, grade='N/A', status='draft')
            return redirect('subject_detail', pk=pk)
    
    context = {
        'subject': subject,
        'enrolled_students': enrolled_students,
        'available_students': available_students,
        'search_query': search_query,
    }
    return render(request, 'subjects/subject_detail.html', context)

@login_required
def subject_create(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('subject_list')
    else:
        form = SubjectForm()
    return render(request, 'subjects/subject_form.html', {'form': form})

@login_required
def subject_update(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        form = SubjectForm(request.POST, instance=subject)
        if form.is_valid():
            form.save()
            return redirect('subject_detail', pk=subject.pk)
    else:
        form = SubjectForm(instance=subject)
    return render(request, 'subjects/subject_form.html', {'form': form})

@login_required
def subject_delete(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        subject.delete()
        return redirect('subject_list')
    return render(request, 'subjects/subject_confirm_delete.html', {'subject': subject})

@login_required
def unenroll_student(request, subject_pk, student_pk):
    subject = get_object_or_404(Subject, pk=subject_pk)
    student = get_object_or_404(Student, pk=student_pk)
    GradeRecord.objects.filter(subject=subject, student=student).delete()
    return redirect('subject_detail', pk=subject_pk)
