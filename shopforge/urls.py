from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerUIView
from shopforge.apps.payments.views import CreatePaymentIntentView, stripe_webhook

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerUIView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/payments/orders/<uuid:order_id>/pay/", CreatePaymentIntentView.as_view()),
    path("api/webhooks/stripe/", stripe_webhook),
]
