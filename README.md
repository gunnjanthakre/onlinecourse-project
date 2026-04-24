# OnlineCourse Django Final Project

A complete Django Online Course application with exam functionality.

## Features Implemented

1. ✅ **Models**: `Question`, `Choice`, `Submission` models
2. ✅ **Admin**: `QuestionInline`, `ChoiceInline`, `QuestionAdmin`, `LessonAdmin`
3. ✅ **Templates**: Course details with questions/choices, Exam result page
4. ✅ **Views**: `submit()` and `show_exam_result()` functions
5. ✅ **URLs**: Routes for `submit` and `show_exam_result`

## Quick Start

### 1. Install & Setup
```bash
cd onlinecourse_project
chmod +x setup.sh
bash setup.sh
```

### 2. Run the server
```bash
cd myproject
python manage.py runserver
```

### 3. Visit the app
- **App**: http://127.0.0.1:8000
- **Admin**: http://127.0.0.1:8000/admin (login: `admin` / `admin123`)

## Project Structure

```
myproject/
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── onlinecourse/
    ├── models.py          # Question, Choice, Submission models
    ├── admin.py           # Admin registrations with Inlines
    ├── views.py           # submit() and show_exam_result()
    ├── urls.py            # URL patterns
    └── templates/
        └── onlinecourse/
            ├── course_list_bootstrap.html
            ├── course_details_bootstrap.html    # Shows questions & choices
            ├── exam_result_bootstrap.html       # Shows exam results
            ├── user_login_bootstrap.html
            └── user_registration_bootstrap.html
```

## How to Take an Exam

1. Register/Login at the app
2. Enroll in "Introduction to Python"
3. Answer the exam questions on the course detail page
4. Click **Submit Exam**
5. View your score and detailed results

## Sample Data

The setup script creates a sample course "Introduction to Python" with:
- 3 lessons
- 3 exam questions (4 total points)
- Multiple choice answers

## Passing Score

A score of **80% or higher** shows "Congratulations!" message.
