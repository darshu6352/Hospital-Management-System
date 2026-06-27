from django.shortcuts import render, redirect
from .models import Doctor, Patient, Problems
from django.shortcuts import redirect, get_object_or_404
from django.db.models import Q

# Create your views here.

def home(request):
    return render(request,  'home.html')

def aboute(request):
    data = Doctor.objects.all()
    return render(request, "aboute.html", {'data': data})

def information(request):
    if request.method == "POST":
        name = request.POST.get('name')
        number = request.POST.get('number')
        email = request.POST.get('email')
        address = request.POST.get('address')
        disease = request.POST.get('disease')


        Patient.objects.create(
            name=name,
            number=number,
            email=email,
            address=address,
            disease=disease
        )
        return redirect("information")
    return render(request, 'information.html')

'''
def problems(request):
    return render(request, 'problems.html')
'''
#**************************************** Admin site ****************************************


def Deshbord(request):
    data = Doctor.objects.all()
    Problem = Problems.objects.all()

    return render(
        request,
        'admin/Deshbord.html',
        {
            'data': data,
            'Problem': Problem,
        }
    )

def aboute(request):
    data = Doctor.objects.all()
    Problem = Problems.objects.all()
    return render(request,'aboute.html',{
        'Problem': Problem,
        'data': data
   }
)


def Add_Doctor(request):
    if request.method == "POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        timing = request.POST.get('timing')
        hospital = request.POST.get('hospital')
        address = request.POST.get('address')
        image = request.FILES.get('img')

        if not name or not phone or not timing or not hospital:
            return render(request, "admin/Add_Doctor.html", {
            "error": "All fields are required"
        })

        Doctor.objects.create(
            name=name,
            phone=phone,
            timing=timing,
            hospital=hospital,
            address=address,
            image=image
        )
        return redirect('Doctor')
    
    data=Doctor.objects.all()
    return render(request, "admin/Add_Doctor.html",{'data': data})


def del_Doctor(request, id):
    data = get_object_or_404(Doctor, id=id)
    data.delete()
    return redirect('Deshbord') 

def edit_Doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)

    if request.method == "POST":
        doctor.name = request.POST.get('name')
        doctor.phone = request.POST.get('phone')
        doctor.timing = request.POST.get('timing')
        doctor.hospital = request.POST.get('hospital')
        doctor.address = request.POST.get('address')

        if request.FILES.get('img'):
            doctor.image = request.FILES.get('img')

        doctor.save()
        return redirect('Deshbord')

    return render(request, 'admin/edit_Doctor.html', {'doctor': doctor})

def edit_Patient(request, id):
    patient = get_object_or_404(Patient, id=id)

    if request.method == "POST":
        patient.name = request.POST.get('name')
        patient.number = request.POST.get('number')
        patient.email = request.POST.get('email')
        patient.address = request.POST.get('address')
        patient.disease = request.POST.get('disease')

        patient.save()
        return redirect('Patient_info')
    
    return render(request, "admin/edit_Patient.html",{'patient': patient})


def Patient_info(request):
    data = Patient.objects.all()
    return render(request, 'admin/Patient_info.html',{'data': data}) 

def del_Patient(request, id):
    data = get_object_or_404(Patient, id=id)
    data.delete()
    return redirect('Patient') 



def Add_Problems(request):
    if request.method == "POST":
        name = request.POST.get('name')
        solution = request.POST.get('solution')
        Information = request.POST.get('Information')

        img = request.FILES.get('img')

        Problems.objects.create(
            name=name,
            solution=solution,
            Information=Information,
            img=img,
        )

        return redirect('Problems')

    return render(request, 'admin/Add_Problems.html')

def del_problem(request, id):
    data = get_object_or_404(Problems,  id=id)
    data.delete()
    return redirect('Deshbord')
def edit_problem(request, id):
    problem = get_object_or_404(Problems, id=id)

    if request.method == "POST":
        problem.name = request.POST.get('name')
        problem.solution = request.POST.get('solution')
        problem.Information = request.POST.get('Information')

        if 'img' in request.FILES:
            problem.img = request.FILES['img']

        problem.save()
        return redirect("Deshbord")

    return render(request, 'admin/edit_problem.html', {'problem': problem})


def product_detail(request, id):
    produ = Problems.objects.get(id=id)
    return render(request, 'product_detail.html', {'produ': produ})


def body_content(request):
    part = request.GET.get('part')

    products = Problems.objects.filter(
        body_part=part
    )

    return render(
        request,
        'body_content.html',
        {
            'products': products,
            'part': part,
        }
    )
