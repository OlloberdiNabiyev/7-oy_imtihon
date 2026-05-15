from django import forms
from .models import Comment,Reservation


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['full_name','phone_number','day','time','number_people']
