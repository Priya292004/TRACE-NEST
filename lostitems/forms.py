from datetime import date
from django import forms
from .models import LostItemReport, ItemCategory


class LostItemReportForm(forms.ModelForm):
    class Meta:
        model = LostItemReport
        fields = [
            "item_name",
            "category",
            "description",
            "last_seen_date",
            "approximate_location",
            "distinguishing_features",
            "photograph",
        ]
        widgets = {
            "item_name": forms.TextInput(attrs={
                "placeholder": "Example: Black Samsung mobile phone",
                "maxlength": 120,
            }),
            "category": forms.Select(),
            "description": forms.Textarea(attrs={
                "rows": 4, "placeholder": "Describe the item clearly..."
            }),
            "last_seen_date": forms.DateInput(attrs={"type": "date"}),
            "approximate_location": forms.TextInput(attrs={
                "placeholder": "Example: College library, first floor"
            }),
            "distinguishing_features": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Colour, brand, marks, stickers or other identifying details..."
            }),
            "photograph": forms.ClearableFileInput(attrs={"accept": "image/jpeg,image/png,image/webp"}),
        }
        labels = {
            "last_seen_date": "Date last seen",
            "approximate_location": "Approximate last-seen location",
            "distinguishing_features": "Distinguishing features",
            "photograph": "Item photograph (optional)",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["category"].queryset = ItemCategory.objects.filter(is_active=True)
        self.fields["category"].empty_label = "Select a category"

    def clean_last_seen_date(self):
        value = self.cleaned_data["last_seen_date"]
        if value > date.today():
            raise forms.ValidationError("The last-seen date cannot be in the future.")
        return value

    def clean_item_name(self):
        value = self.cleaned_data["item_name"].strip()
        if len(value) < 2:
            raise forms.ValidationError("Enter an item name with at least 2 characters.")
        return value

    def clean_approximate_location(self):
        value = self.cleaned_data["approximate_location"].strip()
        if len(value) < 3:
            raise forms.ValidationError("Enter a more specific approximate location.")
        return value

    def clean_photograph(self):
        image = self.cleaned_data.get("photograph")
        if image:
            if image.size > 5 * 1024 * 1024:
                raise forms.ValidationError("The photograph must be 5 MB or smaller.")
            allowed = {"image/jpeg", "image/png", "image/webp"}
            if getattr(image, "content_type", "") not in allowed:
                raise forms.ValidationError("Upload a JPG, PNG or WEBP image.")
        return image
