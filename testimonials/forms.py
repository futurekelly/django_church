# testimonials/forms.py
from django import forms
from .models import Testimonial

class TestimonialForm(forms.ModelForm):
    text = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 6,
            'placeholder': 'Share how God has been good to you this week...',
            'class': 'w-full p-4 rounded-lg focus:outline-none',
            'maxlength': 300
        }),
        label='Your Testimony',
        help_text='Maximum 300 characters • Visible for 24 hours'
    )

    class Meta:
        model = Testimonial
        fields = ['text']