from datetime import date, timedelta
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import ItemCategory, LostItemReport


class LostItemReportingTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="priya_test", password="TestPassword123!"
        )
        self.category = ItemCategory.objects.create(name="Electronics")
        self.client.login(username="priya_test", password="TestPassword123!")

    def test_user_can_submit_lost_report(self):
        response = self.client.post(reverse("create_lost_report"), {
            "item_name": "Black mobile phone",
            "category": self.category.pk,
            "description": "Black phone with a blue case.",
            "last_seen_date": date.today() - timedelta(days=1),
            "approximate_location": "College library",
            "distinguishing_features": "Small scratch near camera",
        })
        self.assertEqual(response.status_code, 302)
        report = LostItemReport.objects.get()
        self.assertEqual(report.owner, self.user)
        self.assertTrue(report.reference.startswith("TN-LST-"))
        self.assertEqual(report.status, LostItemReport.Status.ACTIVE)

    def test_future_last_seen_date_is_rejected(self):
        response = self.client.post(reverse("create_lost_report"), {
            "item_name": "Wallet",
            "category": self.category.pk,
            "description": "Brown leather wallet.",
            "last_seen_date": date.today() + timedelta(days=1),
            "approximate_location": "Bus stop",
            "distinguishing_features": "",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(LostItemReport.objects.count(), 0)

    def test_user_cannot_view_another_users_report(self):
        other = get_user_model().objects.create_user(
            username="other", password="TestPassword123!"
        )
        report = LostItemReport.objects.create(
            owner=other,
            item_name="Keys",
            category=self.category,
            description="Two keys on a ring.",
            last_seen_date=date.today(),
            approximate_location="Reception",
        )
        response = self.client.get(reverse("lost_item_detail", args=[report.pk]))
        self.assertEqual(response.status_code, 404)

    def test_closed_report_cannot_be_edited(self):
        report = LostItemReport.objects.create(
            owner=self.user,
            item_name="ID card",
            category=self.category,
            description="College ID card.",
            last_seen_date=date.today(),
            approximate_location="Canteen",
            status=LostItemReport.Status.CLOSED,
        )
        response = self.client.get(reverse("edit_lost_report", args=[report.pk]))
        self.assertEqual(response.status_code, 302)
