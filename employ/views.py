from django.shortcuts import render, redirect
from employ.forms import employinfo
from employ.models import employ

# Create your views here.
def home_view(request):
    template_names = 'employ.html'
    return render(request, template_names)
            
def employ_create(request):
    if request.method == 'GET':
        print('Default Method:-', request.method)
        form = employinfo()

        template_names = 'employcreate.html'
        context = {'form': form}
        return render(request, template_names, context)
    
    elif request.method == 'POST':
        print('Method==>', request.method)
        print('Client Request :-', request.POST)
        form = employinfo(request.POST)

        if form.is_valid():
            Employ_name = form.cleaned_data['name']
            Employ_address = form.cleaned_data['address']
            Employ_father_name = form.cleaned_data['father_name']
            Employ_mother_name = form.cleaned_data['mother_name']
            Employ_gender = form.cleaned_data['gender']
            Employ_email = form.cleaned_data['email']
            Employ_salary = form.cleaned_data['salary']

            print('Employs Details')
            print('Employ Name is:-', Employ_name)
            print('Employ address is:-', Employ_address)
            print('Employ father_Name is:-', Employ_father_name)
            print('Employ mother_Name is:-', Employ_mother_name)
            print('Employ gender is:-', Employ_gender)
            print('Employ email is:-', Employ_email)
            print('Employ salary is:-', Employ_salary)


            obj = employ(name = Employ_name, address = Employ_address,father_name = Employ_father_name,mother_name = Employ_mother_name,gender = Employ_gender,email = Employ_email,salary = Employ_salary)
            
            obj.save()

            return redirect('employ_list')


           
        else:
            print('Form Error:-', form.errors)  


def employ_list(request):
    if request.method == 'GET': 
        print('employ list')
        records = employ.objects.all()
        print('records:',records)

        template_name = 'employlist.html'
        context = {'records':records}             
        return render(request,template_name,context)
    
def employ_delete(request,record_id):
    if request.method == 'GET':
        print("Request for delete Employ id",record_id)

        record = employ.objects.get(id=record_id)
        print('Record to be deleted:',record.name)
        record.delete()
        return redirect('employ_list')
    
def employ_update(request, record_id):
    # Record database se lana
    record = employ.objects.get(id=record_id)
    
    if request.method == 'POST':
        form = employinfo(request.POST)
        if form.is_valid():
            # Purane record ko naye data se update karna
            record.name = form.cleaned_data['name']
            record.address = form.cleaned_data['address']
            record.father_name = form.cleaned_data['father_name']
            record.mother_name = form.cleaned_data['mother_name']
            record.gender = form.cleaned_data['gender']
            record.email = form.cleaned_data['email']
            record.salary = form.cleaned_data['salary']
            
            record.save()
            return redirect('employ_list')
    else:
        # GET Request: Form ko purane data ke sath pre-fill karna
        initial_data = {
            'name': record.name,
            'address': record.address,
            'father_name': record.father_name,
            'mother_name': record.mother_name,
            'gender': record.gender,
            'email': record.email,
            'salary': record.salary,
        }
        form = employinfo(initial=initial_data)

    return render(request, 'employ_update.html', {'form': form})