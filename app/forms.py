from django import forms
from .models import Images,Videos,Person

class images_uplod(forms.ModelForm):
    class Meta:
        model=Images
        fields='__all__'
    
    widgets={
        'tittle':forms.TextInput(attrs={
            'class':'input-box',
            'placeholder':"enter in the name",
            
        }),
    }
    
class vedio_up(forms.ModelForm):
    class Meta:
        model=Videos
        fields="__all__"
    
    
    widgets={
        'titte':forms.TextInput(attrs={
          "class":"input-box" ,
          'placeholder':"enter in the vedois tittle" 
            
        }),
    }
       
class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = "__all__"
    
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Name'
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Age'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Phone'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Email'
            }),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
        
        