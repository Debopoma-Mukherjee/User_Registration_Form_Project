
from django.http import JsonResponse
from .models import User,City,State
from django.shortcuts import render, redirect
from .forms import UserRegistrationForm
from django.contrib.auth.decorators import login_required


def home(request):
    if request.method == "POST": 
        form = UserRegistrationForm(request.POST,request.FILES)
        if form.is_valid():     # ← custom validation runs here
            form.save()         # ← saves to the database
            return redirect('list')  # redirect after saving
    else:
        form = UserRegistrationForm()

    return render(request, 'home.html', {'form': form})


def check_email(request):
    email = request.GET.get("email", "")

    exists = False

    if email != "":
        exists = User.objects.filter(email=email).exists()

    return JsonResponse({"exists": exists})

def load_cities(request):
    state_id = request.GET.get("state_id")
    cities = City.objects.filter(state_id=state_id)

    data = [{"id": city.id, "name": city.name} for city in cities]

    return JsonResponse(data, safe=False)

@login_required
def list(request):
    states=State.objects.all()
    res=render(request,"list.html",{
        "states":states
    })
    return res

@login_required
def user_list_api(request):
    draw   = int(request.GET.get('draw', 1))
    start  = int(request.GET.get('start', 0))
    length = int(request.GET.get('length', 10))

    name   = request.GET.get('name', '')
    gender = request.GET.get('gender', '')
    state  = request.GET.get('state', '')

    queryset = User.objects.select_related('state').all()

    # 🔍 FILTERING
    if name:
        queryset = queryset.filter(name__icontains=name)

    if gender:
        queryset = queryset.filter(gender=gender)

    if state:
        queryset = queryset.filter(state__name__icontains=state)

    total_records = queryset.count()

    # 📄 PAGINATION
    users = queryset[start:start + length]

    data = []
    for index, user in enumerate(users, start=start + 1):
        data.append({
            "reg_no": index,
            "photo": user.photo.url if user.photo else "No Photo",
            "name": user.name,
            "gender": user.gender,
            "state": user.state.name if user.state else ""
        })

    return JsonResponse({
        "draw": draw,
        "recordsTotal": total_records,
        "recordsFiltered": total_records,
        "data": data
    })
