from django.shortcuts import render, redirect, get_object_or_404
from .models import Images, Videos, Person
from .forms import images_uplod, vedio_up, PersonForm


# IMAGE UPLOAD PAGE
def connection(request):
    images = Images.objects.all()

    if request.method == "POST":
        form = images_uplod(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('images')
    else:
        form = images_uplod()

    return render(request, 'images.html', {'form': form, 'model': images})


# IMAGE LIST PAGE
def imuplo(request):
    data = Images.objects.all()
    return render(request, 'imuplo.html', {'model': data})


# IMAGE DELETE
def delete_image(request, id):
    image = get_object_or_404(Images, id=id)
    image.delete()
    return redirect('images')


# VIDEO UPLOAD
def connect(request):
    videos = Videos.objects.all()

    if request.method == "POST":
        form = vedio_up(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('uploadingv')
    else:
        form = vedio_up()

    return render(request, 'vedios.html', {'videos': videos, 'form': form})


# VIDEO LIST
def image_conn(request):
    videos = Videos.objects.all()
    return render(request, 'veupload.html', {"devils": videos})


# VIDEO DELETE
def images_deleting(request, id):
    video = get_object_or_404(Videos, id=id)
    video.delete()
    return redirect('uploadingv')


# PERSON CRUD HOME
def home(request):
    data = Person.objects.all()

    if request.method == "POST":
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PersonForm()

    return render(request, "home.html", {"form": form, "data": data})


# UPDATE PERSON
def update_person(request, id):
    person = get_object_or_404(Person, id=id)

    if request.method == "POST":
        form = PersonForm(request.POST, instance=person)
        if form.is_valid():
            form.save()
            return redirect('/table/')
    else:
        form = PersonForm(instance=person)

    return render(request, "upate.html", {"form": form})


# DELETE PERSON
def delete_person(request, id):
    person = get_object_or_404(Person, id=id)
    person.delete()
    return redirect('/table/')