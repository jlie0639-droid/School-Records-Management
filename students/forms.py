from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ["first_name", "last_name", "student_class", "age"]

    def clean_first_name(self):
        first_name = self.cleaned_data["first_name"].strip()

        if not first_name:
            raise forms.ValidationError("First name cannot be empty.")

        return first_name.title()

    def clean_last_name(self):
        last_name = self.cleaned_data["last_name"].strip()

        if not last_name:
            raise forms.ValidationError("Last name cannot be empty.")

        return last_name.title()

    def clean_student_class(self):
        student_class = self.cleaned_data["student_class"].strip().upper()

        if not student_class:
            raise forms.ValidationError("Class cannot be empty.")

        return student_class

    def clean_age(self):
        age = self.cleaned_data["age"]

        if age < 3 or age > 100:
            raise forms.ValidationError(
                "Please enter a valid student age."
            )

        return age