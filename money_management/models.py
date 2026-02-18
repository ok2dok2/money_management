from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import User


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="作成日時")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新日時")

    class Meta:
        abstract = True


class Housekeeping_book(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    year = models.CharField(max_length=2)
    month = models.CharField(max_length=2)


class Housekeeping_book_item(models.Model):
    class Category(models.TextChoices):
        EXPENSE = "expense", "支出"
        INCOME = "income", "収入"

    Housekeeping_book = models.ForeignKey(Housekeeping_book, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    category = models.CharField(
        max_length=10,
        choices=Category.choices,
    )


class Equipment(models.Model):
    class Status(models.TextChoices):
        APPROVED = "Approved", "承認"
        PENDING = "Pending", "未承認"

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )


class Project(models.Model):
    name = models.CharField(max_length=100)
    members = models.ManyToManyField(User, through="Membership")  # 中間テーブルを指定


# 真ん中のテーブル（中間テーブル）
class Membership(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    joined_at = models.DateTimeField(auto_now_add=True)
