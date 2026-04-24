#!/bin/bash
set -e

echo "========================================="
echo "  OnlineCourse Django Project Setup"
echo "========================================="

cd myproject

echo ""
echo "[1/4] Installing dependencies..."
pip install -r ../requirements.txt --quiet

echo ""
echo "[2/4] Running migrations..."
python manage.py makemigrations onlinecourse
python manage.py migrate

echo ""
echo "[3/4] Creating superuser (admin / admin123)..."
python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created: admin / admin123')
else:
    print('Superuser already exists')
"

echo ""
echo "[4/4] Loading sample course data..."
python manage.py shell -c "
from onlinecourse.models import Course, Lesson, Question, Choice
from datetime import date
import os

os.makedirs('media/course_images', exist_ok=True)

if not Course.objects.exists():
    course = Course.objects.create(
        name='Introduction to Python',
        description='Learn Python programming from scratch with hands-on exercises.',
        pub_date=date.today(),
        total_enrollment=1,
    )
    Lesson.objects.create(course=course, title='Variables and Data Types', order=1, content='Learn about integers, strings, lists, and dictionaries in Python.')
    Lesson.objects.create(course=course, title='Control Flow', order=2, content='Understand if/else statements, for loops, and while loops.')
    Lesson.objects.create(course=course, title='Functions', order=3, content='How to define and call functions, parameters and return values.')

    q1 = Question.objects.create(course=course, content='Which of the following are valid Python data types?', grade=2)
    Choice.objects.create(question=q1, content='int', is_correct=True)
    Choice.objects.create(question=q1, content='str', is_correct=True)
    Choice.objects.create(question=q1, content='char', is_correct=False)
    Choice.objects.create(question=q1, content='float', is_correct=True)

    q2 = Question.objects.create(course=course, content='What keyword is used to define a function in Python?', grade=1)
    Choice.objects.create(question=q2, content='function', is_correct=False)
    Choice.objects.create(question=q2, content='def', is_correct=True)
    Choice.objects.create(question=q2, content='func', is_correct=False)
    Choice.objects.create(question=q2, content='define', is_correct=False)

    q3 = Question.objects.create(course=course, content='Which loop is used to iterate over a sequence in Python?', grade=1)
    Choice.objects.create(question=q3, content='for loop', is_correct=True)
    Choice.objects.create(question=q3, content='repeat loop', is_correct=False)
    Choice.objects.create(question=q3, content='foreach loop', is_correct=False)
    Choice.objects.create(question=q3, content='while loop', is_correct=False)

    print('Sample course created with 3 lessons and 3 questions!')
else:
    print('Course data already exists.')
"

echo ""
echo "========================================="
echo "  ✅ Setup Complete!"
echo "========================================="
echo ""
echo "  Run the server:  python manage.py runserver"
echo "  App URL:         http://127.0.0.1:8000"
echo "  Admin URL:       http://127.0.0.1:8000/admin"
echo "  Admin login:     admin / admin123"
echo ""
echo "  Test user login: Register a new account at the app"
echo "========================================="
