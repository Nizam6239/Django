from django.contrib import admin
from .models import ButterflyVarity, ButterflyReview, Store, ButterflyCertificate

# Register your models here.
class ButterFlyReviewInline(admin.TabularInline):
    model = ButterflyReview
    extra = 2

class ButterflyVarityAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'date')
    inlines = [ButterFlyReviewInline]

class storeAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    filter_horizontal = ('butterfly_varieties',)

class ButterflyCertificationAdmin(admin.ModelAdmin):
    list_display = ('butterfly', 'certificate_number')



admin.site.register(ButterflyVarity, ButterflyVarityAdmin)
admin.site.register(Store, storeAdmin)
admin.site.register(ButterflyCertificate, ButterflyCertificationAdmin)

