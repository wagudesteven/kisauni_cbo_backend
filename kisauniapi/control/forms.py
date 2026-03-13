from django import forms
from biodata.models import Member, Dependent, Document
from governance.models import GovernanceLeader,Constitution,WelfareDistribution
from events.models import  Event,NewsItem,SliderImage

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = "__all__"

class DependentForm(forms.ModelForm):
    class Meta:
        model = Dependent
        fields = "__all__"

class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = "__all__"

class GovernanceLeaderForm(forms.ModelForm):
    class Meta:
        model = GovernanceLeader
        fields = "__all__"

class ConstitutionForm(forms.ModelForm):
    class Meta:
        model = Constitution
        fields = "__all__"

class WelfareDistributionForm(forms.ModelForm):
    class Meta:
        model = WelfareDistribution
        fields = "__all__"

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = "__all__"

class NewsItemForm(forms.ModelForm):
    class Meta:
        model = NewsItem
        fields = "__all__"

class SliderImageForm(forms.ModelForm):
    class Meta:
        model = SliderImage
        fields = "__all__"