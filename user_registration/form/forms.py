from django import forms
from .models import User, State, City

class UserRegistrationForm(forms.ModelForm):

    gender = forms.ChoiceField(
        choices=[
            ('M', 'Male'),
            ('F', 'Female'),
        ],
        widget=forms.RadioSelect(attrs={"required": "required"}),
        required=True,
    )

    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={"class": "form-control"}),
    )

    dob = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'required': 'required'}),
        required=True
    )

    mobile = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Enter mobile number"
        })
    )

    phone = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Enter phone number"
        })
    )

    state = forms.ModelChoiceField(
        queryset=State.objects.all(),
        widget=forms.Select(attrs={"class": "form-control"}),
        required=True
    )

    city = forms.ModelChoiceField(
        queryset=City.objects.none(),
        widget=forms.Select(attrs={"class": "form-control"}),
        required=False
    )
    
    HOBBY_CHOICES = [
        ('chess', 'Chess'),
        ('cricket', 'Cricket'),
        ('football', 'Football'),
        ('hockey', 'Hockey'),
    ]
    hobbies = forms.MultipleChoiceField(
        choices=HOBBY_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    # ---------------------------------------------------------
    #   ADD THIS __init__ FUNCTION HERE (inside the form class)
    # ---------------------------------------------------------
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # CASE 1: User selected a state and submitted (POST)
        if 'state' in self.data:
            try:
                state_id = int(self.data.get('state'))
                self.fields['city'].queryset = City.objects.filter(state_id=state_id)
            except:
                self.fields['city'].queryset = City.objects.none()

        # CASE 2: Editing existing user (not needed for new form but keeps it safe)
        elif self.instance.pk:
            self.fields['city'].queryset = self.instance.state.city_set.all()

    # ---------------------------------------------------------
    def clean_hobbies(self):
        hobbies = self.cleaned_data.get("hobbies")
        return ",".join(hobbies) if hobbies else ""

    class Meta:
        model = User
        fields = ['name', 'email', 'gender', 'dob', 'mobile', 'phone', 'state', 'city','hobbies','photo']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter your name',
                'class': 'form-control'
            }),
        }
