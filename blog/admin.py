from django.contrib import admin
from .models import Brand, Phone, Game, Battery, Country


# =========================
# 🔋 Battery Inline (1-to-1)
# =========================
class BatteryInline(admin.StackedInline):
    model = Battery
    extra = 0


# =========================
# 📱 Phone Admin
# =========================
@admin.register(Phone)
class PhoneAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'model', 'price', 'brand')
    search_fields = ('name', 'model')
    list_filter = ('brand', 'countries')

    # 🔥 Many-to-Many uchun qulay UI
    filter_horizontal = ('games', 'countries')

    inlines = [BatteryInline]


# =========================
# 🏷 Brand Admin
# =========================
@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


# =========================
# 🎮 Game Admin
# =========================
@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'size')
    search_fields = ('name',)


# =========================
# 🌍 Country Admin
# =========================
@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


# =========================
# 🔋 Battery Admin
# =========================
@admin.register(Battery)
class BatteryAdmin(admin.ModelAdmin):
    list_display = ('id', 'phone', 'capacity')