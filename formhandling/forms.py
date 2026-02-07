from django import forms


class ContactForm(forms.Form):
    number = forms.IntegerField()

class UploadFileForm(forms.Form):
    file = forms.FileField()
