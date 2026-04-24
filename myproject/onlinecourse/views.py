from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.http import HttpResponseRedirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.urls import reverse
import logging

from .models import Course, Enrollment, Lesson, Question, Choice, Submission

logger = logging.getLogger(__name__)


def registration_request(request):
    context = {}
    if request.method == 'GET':
        return render(request, 'onlinecourse/user_registration_bootstrap.html', context)
    elif request.method == 'POST':
        username = request.POST['username']
        password = request.POST['psw']
        first_name = request.POST['firstname']
        last_name = request.POST['lastname']
        user_exist = False
        try:
            User.objects.get(username=username)
            user_exist = True
        except:
            logger.error("New user")
        if not user_exist:
            user = User.objects.create_user(
                username=username, first_name=first_name, last_name=last_name, password=password
            )
            login(request, user)
            return redirect("onlinecourse:index")
        else:
            context['message'] = "User already exists."
            return render(request, 'onlinecourse/user_registration_bootstrap.html', context)


def login_request(request):
    context = {}
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['psw']
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('onlinecourse:index')
        else:
            context['message'] = "Invalid username or password."
            return render(request, 'onlinecourse/user_login_bootstrap.html', context)
    else:
        return render(request, 'onlinecourse/user_login_bootstrap.html', context)


def logout_request(request):
    logout(request)
    return redirect('onlinecourse:index')


def index(request):
    context = {}
    if request.user.is_authenticated:
        courses = Course.objects.filter(total_enrollment__gt=0)
        enrolled_courses = request.user.enrollment_set.values_list('course_id', flat=True)
        for course in courses:
            if course.id in enrolled_courses:
                course.is_enrolled = True
        context['course_list'] = courses
    else:
        context['course_list'] = Course.objects.filter(total_enrollment__gt=0)
    return render(request, 'onlinecourse/course_list_bootstrap.html', context)


@login_required
def enroll(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    user = request.user
    is_enrolled = Enrollment.objects.filter(user=user, course=course).exists()
    if not is_enrolled and user.is_authenticated:
        Enrollment.objects.create(user=user, course=course, mode='honor')
        course.total_enrollment += 1
        course.save()
    return HttpResponseRedirect(reverse(viewname='onlinecourse:course_details', args=(course.id,)))


def course_details(request, course_id):
    context = {}
    course = get_object_or_404(Course, pk=course_id)
    context['course'] = course
    return render(request, 'onlinecourse/course_details_bootstrap.html', context)


@login_required
def submit(request, course_id):
    """Handle exam submission"""
    user = request.user
    course = get_object_or_404(Course, pk=course_id)

    try:
        enrollment = Enrollment.objects.get(user=user, course=course)
    except Enrollment.DoesNotExist:
        return redirect('onlinecourse:course_details', course_id=course_id)

    submission = Submission.objects.create(enrollment=enrollment)

    # Collect submitted choices from POST data
    submitted_choice_ids = []
    for key, values in request.POST.lists():
        if key.startswith('choice'):
            for v in values:
                submitted_choice_ids.append(int(v))

    submission.choices.set(submitted_choice_ids)
    submission.save()

    return HttpResponseRedirect(
        reverse('onlinecourse:show_exam_result', args=(course_id, submission.id))
    )


@login_required
def show_exam_result(request, course_id, submission_id):
    """Display and evaluate exam result"""
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)

    selected_choice_ids = submission.choices.values_list('id', flat=True)

    total_score = 0
    max_score = 0
    question_results = []

    for question in course.question_set.all():
        max_score += question.grade
        selected_for_question = [
            cid for cid in selected_choice_ids
            if Choice.objects.filter(id=cid, question=question).exists()
        ]
        correct = question.is_correct(selected_for_question)
        if correct:
            total_score += question.grade

        question_results.append({
            'question': question,
            'selected_ids': list(selected_for_question),
            'is_correct': correct,
        })

    passed = total_score >= (max_score * 0.8) if max_score > 0 else False

    context = {
        'course': course,
        'submission': submission,
        'total_score': total_score,
        'max_score': max_score,
        'passed': passed,
        'question_results': question_results,
        'selected_choice_ids': list(selected_choice_ids),
    }
    return render(request, 'onlinecourse/exam_result_bootstrap.html', context)
