from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import Contact
from django.conf import settings
from django.core.mail import EmailMessage
from django.contrib import messages
import os

# Create your views here.



def home(request):
    context = {
        'title':'My Portfolio' ,
        'name': 'Felix Juma',
        'proffesion': 'Software Engineer $ Data Analyst'
        
    }
    return render(request, 'main/home.html',context)

def about(request):
    skills = ['Python Programming', 'Java Programing','JavaScript','C++ Prgramming', 'COBOL programming', 'Data Analytics','Database Administration','Backend Development with Django and Node js', 'Frontend Development with React and Typscript','Project Management','IT Maintenance and Troubleshooting',]
    context = {
        'skills': skills,
        'title': 'Executive Summary',
        'description':'Computer Science graduate with skills in building real-world software systems and supporting operational environments. I have skills in programming languages like Python, java, C++ and Javascript with backend API development in Django and front end development in React framework, I have skills in Data cleaning, Machine learning and AI. I have basic knowledge in  networking concepts and skills in troubleshooting . Strong self-learner with a problem-solving mindset and active GitHub presence.  '
    }
    return render(request, 'main/about.html',context)





def contacts(request):
    if request.method == 'POST':
        form = Contact(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            body = "\n".join(f"{key}: {value}" for key, value in data.items())
            sender = data.get('email')  # must match your email field's name

            email = EmailMessage(
                subject="New message from your portfolio",
                body=body,
                to=[os.environ.get('EMAIL_HOST_USER')],
                reply_to=[sender] if sender else None,
            )
            try:
                email.send()
                messages.success(request, "Your message has been sent.")
                return redirect('main:contacts')
            except Exception as error:
                print(error)  # shows the reason in your terminal
                messages.error(request, "Message not sent. Please try again.")
    else:
        form = Contact()
        
    email_address = 'felixwakhungujuma@gmail.com'
    phone = '+25479437413'
    linkedin = 'https://www.linkedin.com/in/felix-juma-b9abb4249/'
    github = 'https://github.com/jumawakhungufelix'
    
    

    return render(request, 'main/contacts.html', {
        'form': form,
        'email_address': email_address,
        'linkedin': linkedin,
        'github': github,
        'phone': phone
        })

def projects(request):
    project_list = [
        {
            'title': 'Smart Farm System',
            'description': 'Smart farm is a sftware system that is used to track down the state of different farm blocks developed using Node js'
        },
        {
            'title': 'Student Management Portal',
            'description': 'Manages sudents by capturing all the detais including the marks attained and points gained developed using django'
        },
        {
            'title': 'Retail distribution management system',
            'description': 'Manages distribution activities across diferent retail clients with jus a request from online store'
        },
        {
            'title': 'Hospital Management System',
            'description': 'Built a Hospital management system that handles doctors, nurses, patients and wards integrated with SQL database and developed using python',
            'reference': 'https://github.com/jumawakhungufelix/first-advantage-academy/tree/master/Python-programming/week-4/hospital_system'
        },
        {
            'title': 'Police case tracking file system',
            'description': 'Developed an automated police tracking system to help record cases, assign cases to the available officer, update the status of the case recorded and then print a report on the same, developed using COBOL'
        },
        {
            'title':'Library File Mangaement System',
            'description': 'Developed a library File System that is able to add a book, update book details , delete a book, borrow and return a book using python',
            'reference': 'https://github.com/jumawakhungufelix/library-file-management-system'
        }
    ]
    
    context = {
        'projects': project_list,
    }
    return render(request, 'main/projects.html', context)

def experience(request):
    
    
    experiences=[
        {
          'title': 'Video Operator',
          'site': ' Agile Minds Ltd | Kenya June 2026 - November 2026',
          'description': [
              'Reviewed short video clips flagged by AI-enabled surveillance systems in supermarket environments to assess suspected shoplifting and product-concealment activity. ',
              'Manually verified alerts and classified incidents as confirmed theft, not theft, or requiring further review, working to a two-minute feedback target. ',
              'Escalated unclear cases for additional assessment and submitted verification feedback to support timely store-security responses.',
              'Applied visual analysis and consistent judgement to help distinguish suspicious activity from legitimate customer behaviour. ',
             
          ]  
        },
        
        {
          'title': 'Operations, Packaging & Dispatch Supervisor ' ,
          'site': ' Instaveg Company | Kirinyaga County, Kenya September 2023 - April 2026' ,
          'description': [
              'Supervised a team of 10 field staff responsible for harvesting and collecting produce in accordance with handling procedures and quality standards. ',
              'Led a team of 15 employees across packaging, storage and dispatch, coordinating workflows and supporting timely order fulfilment.',
              'Oversaw product quality checks, including packaging integrity, sealing, temperature conditions, weights, quantities and dispatch tallies. ',
              'Coordinated inventory handling and storage to preserve product quality and minimise losses before delivery. ',
              'Provided field-level feedback on produce quality and handling challenges, contributing to improved quality measures and efforts to reduce raw-material waste.',
              'Collaborated across teams during a period when the company approximately doubled in size and expanded into frozen-product production. ',
              'Served as Workers Representative, communicating employee concerns to management and supporting constructive resolutions and positive workplace relations.',

          ]
        },
        {
            'title': 'IT Maintenance Intern ',
            'site': 'Africa AI, Nairobi | Mar 2023 - Sep 2023  ',
            'description': ['Maintained and troubleshot IT infrastructure in an AI-related environment ',
                            'Assisted in ensuring smooth system operations and reliability ']
        },
        {
            'title': 'Cyber Café Assistant & IT Support',
            'site': 'Jose Cyber| 2020 - 2023 ',
            'description':['Provided IT support and troubleshooting for customers ',
                           'Assisted users with online services, applications, and digital transactions   ',
                           'Maintained system functionality and ensured smooth daily operations   ',
                           'Built strong communication skills by assisting non-technical users  ']
        },
        {
            'title': 'Sales Agent & E-commerce Support (Jumia Affiliate Work)  ',
            'site': '2020 - 2023 (Alongside Jose Cyber)  ',
            'description': ['Guided customers on how to place orders through Jumia platform   ', 
                            'Supported first-time users in navigating e-commerce systems  ',
                            'Promoted digital adoption and online purchasing   ',
                            'Participated in small-scale supply of retail grocery items based on demand ']
        },
        
        
    ]
    
    context = {
        'experiences': experiences,
    }
    
    return render(request, 'main/experience.html', context)

