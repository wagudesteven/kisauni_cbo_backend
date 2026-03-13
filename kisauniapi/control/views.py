from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import MemberForm, DependentForm, DocumentForm, GovernanceLeaderForm, ConstitutionForm, WelfareDistributionForm,EventForm,NewsItemForm,SliderImageForm
from biodata.models import Member, Dependent, Document
from governance.models import GovernanceLeader, WelfareDistribution, Constitution
from events.models  import Event,NewsItem,SliderImage

# ---------------- AUTH ---------------- #
def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("dashboard")
        return render(request, "login.html", {"error": "Invalid credentials"})
    return render(request, "login.html")

def admin_logout(request):
    logout(request)
    return redirect("admin_login")

# ---------------- DASHBOARD ---------------- #
@login_required
def dashboard(request):
    return render(request, "dashboard.html")

# ---------------- MEMBER CRUD ---------------- #
@login_required
def member_list(request):
    members = Member.objects.all()
    return render(request, "member_list.html", {"members": members})

@login_required
def member_create(request):
    if request.method == "POST":
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("member_list")
    else:
        form = MemberForm()
    return render(request, "form.html", {"form": form, "title": "Add Member"})

@login_required
def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect("member_list")
    else:
        form = MemberForm(instance=member)
    return render(request, "form.html", {"form": form, "title": "Edit Member"})

@login_required
def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        member.delete()
        return redirect("member_list")
    return render(request, "confirm_delete.html", {"object": member, "title": "Delete Member"})

# ---------------- DEPENDENT CRUD ---------------- #
@login_required
def dependent_list(request):
    dependents = Dependent.objects.all()
    return render(request, "dependent_list.html", {"dependents": dependents})

@login_required
def dependent_create(request):
    if request.method == "POST":
        form = DependentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("dependent_list")
    else:
        form = DependentForm()
    return render(request, "form.html", {"form": form, "title": "Add Dependent"})

@login_required
def dependent_update(request, pk):
    dependent = get_object_or_404(Dependent, pk=pk)
    if request.method == "POST":
        form = DependentForm(request.POST, instance=dependent)
        if form.is_valid():
            form.save()
            return redirect("dependent_list")
    else:
        form = DependentForm(instance=dependent)
    return render(request, "form.html", {"form": form, "title": "Edit Dependent"})

@login_required
def dependent_delete(request, pk):
    dependent = get_object_or_404(Dependent, pk=pk)
    if request.method == "POST":
        dependent.delete()
        return redirect("dependent_list")
    return render(request, "confirm_delete.html", {"object": dependent, "title": "Delete Dependent"})

# ---------------- DOCUMENT CRUD ---------------- #
@login_required
def document_list(request):
    documents = Document.objects.all()
    return render(request, "document_list.html", {"documents": documents})

@login_required
def document_create(request):
    if request.method == "POST":
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("document_list")
    else:
        form = DocumentForm()
    return render(request, "form.html", {"form": form, "title": "Upload Document"})

@login_required
def document_delete(request, pk):
    document = get_object_or_404(Document, pk=pk)
    if request.method == "POST":
        document.delete()
        return redirect("document_list")
    return render(request, "confirm_delete.html", {"object": document, "title": "Delete Document"})

# ---------------- GOVERNANCE LEADER CRUD ---------------- #
@login_required
def leader_list(request):
    leaders = GovernanceLeader.objects.all()
    return render(request, "leader_list.html", {"leaders": leaders})

@login_required
def leader_create(request):
    if request.method == "POST":
        form = GovernanceLeaderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("leader_list")
    else:
        form = GovernanceLeaderForm()
    return render(request, "form.html", {"form": form, "title": "Add Governance Leader"})

@login_required
def leader_update(request, pk):
    leader = get_object_or_404(GovernanceLeader, pk=pk)
    if request.method == "POST":
        form = GovernanceLeaderForm(request.POST, instance=leader)
        if form.is_valid():
            form.save()
            return redirect("leader_list")
    else:
        form = GovernanceLeaderForm(instance=leader)
    return render(request, "form.html", {"form": form, "title": "Edit Governance Leader"})

@login_required
def leader_delete(request, pk):
    leader = get_object_or_404(GovernanceLeader, pk=pk)
    if request.method == "POST":
        leader.delete()
        return redirect("leader_list")
    return render(request, "confirm_delete.html", {"object": leader, "title": "Delete Governance Leader"})

#-----------Constitution CRUD----------
@login_required
def constitution_list(request):
    constitution = Constitution.objects.all()
    return render(request, "constitution.html", {"constitution": constitution})

@login_required
def constitution_create(request):
    if request.method == "POST":
        form = ConstitutionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("constitution_list")
    else:
        form = ConstitutionForm()
    return render(request, "form.html", {"form": form, "title": "Add Constitution"})

@login_required
def constitution_update(request, pk):
    constitution = get_object_or_404(Constitution, pk=pk)
    if request.method == "POST":
        form = ConstitutionForm(request.POST, instance=constitution)
        if form.is_valid():
            form.save()
            return redirect("constitution_list")
    else:
        form = ConstitutionForm(instance=constitution)
    return render(request, "form.html", {"form": form, "title": "Edit Constitution"})

@login_required
def constitution_delete(request, pk):
    constitution = get_object_or_404(Constitution, pk=pk)
    if request.method == "POST":
        constitution.delete()
        return redirect("constitution_list")
    return render(request, "confirm_delete.html", {"object": constitution, "title": "Delete Constitution"})

#-------WELFAREDISTRIBUTION CRUD---------
@login_required
def welfare_distribution(request):
    welfare = WelfareDistribution.objects.all()
    return render(request, "welfare.html", {"welfare": welfare})

@login_required
def welfare_create(request):
    if request.method == "POST":
        form = WelfareDistributionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("welfare_distribution")
    else:
        form = WelfareDistributionForm()
    return render(request, "form.html", {"form": form, "title": "Add welfare distribution"})

@login_required
def welfare_update(request, pk):
    welfare = get_object_or_404(WelfareDistribution, pk=pk)
    if request.method == "POST":
        form = WelfareDistributionForm(request.POST, instance=welfare)
        if form.is_valid():
            form.save()
            return redirect("welfare_distribution")
    else:
        form = WelfareDistributionForm(instance=welfare)
    return render(request, "form.html", {"form": form, "title": "Edit Welfare distribution"})

@login_required
def welfare_delete(request, pk):
    welfare = get_object_or_404(WelfareDistribution, pk=pk)
    if request.method == "POST":
        welfare.delete()
        return redirect("welfare_distribution")
    return render(request, "confirm_delete.html", {"object": welfare, "title": "Delete welfare distribution"})

# ------ Events CRUD ------#
@login_required
def event_list(request):
    event= Event.objects.all()
    return render(request, "event.html", {"event": event})

@login_required
def event_create(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("event_create")
    else:
        form = EventForm()
    return render(request, "form.html", {"form": form, "title": "Add event"})

@login_required
def event_update(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == "POST":
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect("event_list")
    else:
        form = EventForm(instance=event)
    return render(request, "form.html", {"form": form, "title": "Edit Events"})

@login_required
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == "POST":
        event.delete()
        return redirect("event_list")
    return render(request, "confirm_delete.html", {"object": event, "title": "Delete Event"})

# ----------News CRUD ---------#
@login_required
def news_list(request):
    news = NewsItem.objects.all()
    return render(request, "news.html", {"news": news})

@login_required
def news_create(request):
    if request.method == "POST":
        form = NewsItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("news_list")
    else:
        form = NewsItemForm()
    return render(request, "form.html", {"form": form, "title": "Add news"})

@login_required
def news_update(request, pk):
    news = get_object_or_404(NewsItem, pk=pk)
    if request.method == "POST":
        form = NewsItemForm(request.POST, instance=news)
        if form.is_valid():
            form.save()
            return redirect("news_list")
    else:
        form = NewsItemForm(instance=news)
    return render(request, "form.html", {"form": form, "title": "Edit News"})

@login_required
def news_delete(request, pk):
    news = get_object_or_404(NewsItem, pk=pk)
    if request.method == "POST":
        news.delete()
        return redirect("news_list")
    return render(request, "confirm_delete.html", {"object": news, "title": "Delete News"})

#--------Image Slider CRUD -----#

@login_required
def slider_list(request):
    slider = SliderImage.objects.all()
    return render(request, "slider.html", {"slider": slider})

@login_required
def slider_create(request):
    if request.method == "POST":
        form = SliderImageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("slider_list")
    else:
        form = SliderImageForm()
    return render(request, "form.html", {"form": form, "title": "Add Slider Image"})

@login_required
def slider_update(request, pk):
    slider = get_object_or_404(SliderImage, pk=pk)
    if request.method == "POST":
        form = SliderImageForm(request.POST, instance=slider)
        if form.is_valid():
            form.save()
            return redirect("slider_list")
    else:
        form = SliderImageForm(instance=slider)
    return render(request, "form.html", {"form": form, "title": "Edit Slider Image"})

@login_required
def slider_delete(request, pk):
    slider = get_object_or_404(SliderImage, pk=pk)
    if request.method == "POST":
        slider.delete()
        return redirect("slider_list")
    return render(request, "confirm_delete.html", {"object": slider, "title": "Delete Slider Image"})