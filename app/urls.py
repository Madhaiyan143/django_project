from django.urls import path
from . import views



urlpatterns = [

    # IMAGE
    path('home/', views.connection, name="home"),
    path('images/', views.imuplo, name="images"),
    path('delete-image/<int:id>/', views.delete_image, name="delete_image"),

    # VIDEO
    path('vedios/', views.connect, name="vedios"),
    path('uploadingv/', views.image_conn, name="uploadingv"),
    path('delete-video/<int:id>/', views.images_deleting, name="vedios_deleting"),

    # PERSON CRUD
    path('table/', views.home, name="table"),
    path('update/<int:id>/', views.update_person, name="update_person"),
    path('delete-person/<int:id>/', views.delete_person, name="delete_person"),
]