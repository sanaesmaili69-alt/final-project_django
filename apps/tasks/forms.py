
from django import forms

from .models import Task


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task

        fields = [
            'title',
            'description',
            'priority',
            'status',
            'due_date',
        ]

        widgets = {
            'title': forms.TextInput(
                attrs={
                    'placeholder': 'Task title'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'placeholder': 'Task description',
                    'rows': 5
                }
            ),

            'due_date': forms.DateInput(
                attrs={
                    'type': 'date'
                }
            ),
        }

    def clean_title(self):
        title = self.cleaned_data['title']

        title = title.strip()

        if not title:
            raise forms.ValidationError(
                'Task title cannot be empty.'
            )

        return title
