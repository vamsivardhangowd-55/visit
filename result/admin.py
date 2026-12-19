from django.contrib import admin
from result.models import Login, Contactus, Booking, Payment, Signin


class LoginAdmin(admin.ModelAdmin):
    list_display = ('lemail', 'lpassword')


admin.site.register(Login, LoginAdmin)


class ContactusAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'mobile_number', 'email_id', 'query_text')


admin.site.register(Contactus, ContactusAdmin)


class BookingAdmin(admin.ModelAdmin):
    list_display = ('location', 'destination')


admin.site.register(Booking, BookingAdmin)


class PaymentAdmin(admin.ModelAdmin):
    list_display = ('name', 'card', 'number', 'expiry', 'ccv')


admin.site.register(Payment, PaymentAdmin)


class SigninAdmin(admin.ModelAdmin):
    list_display = ('suname', 'suemail', 'supassword')


admin.site.register(Signin, SigninAdmin)
# Register your models here.
