from django.db import models


# =========================
# 🟡 1-to-Many (Brand → Phone)
# =========================
class Brand(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# =========================
# 🌍 Country Model
# =========================
class Country(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# =========================
# 🔵 MAIN MODEL (Phone)
# =========================
class Phone(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, null=True, blank=True)

    name = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    price = models.IntegerField()

    # 🎮 Games
    games = models.ManyToManyField('Game', blank=True)

    # 🌍 Countries (qo‘shildi)
    countries = models.ManyToManyField(Country, blank=True)

    def __str__(self):
        return self.name


# =========================
# 🔵 1-to-1 (Phone ↔ Battery)
# =========================
class Battery(models.Model):
    phone = models.OneToOneField(Phone, on_delete=models.CASCADE)
    capacity = models.IntegerField(help_text="mAh")

    def __str__(self):
        return f"{self.phone.name} battery"


# =========================
# 🟢 Game model
# =========================
class Game(models.Model):
    name = models.CharField(max_length=100)
    size = models.IntegerField(help_text="MB")

    def __str__(self):
        return self.name