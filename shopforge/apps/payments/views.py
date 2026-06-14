import stripe
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from shopforge.apps.orders.models import Order
from shopforge.apps.payments.models import Payment

stripe.api_key = settings.STRIPE_SECRET_KEY

class CreatePaymentIntentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, order_id):
        try:
            order = Order.objects.get(id=order_id, user=request.user)
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=status.HTTP_404_NOT_FOUND)

        if hasattr(order, "payment") and order.payment.status == "succeeded":
            return Response({"error": "Order already paid"}, status=status.HTTP_400_BAD_REQUEST)

        amount_cents = int(order.total * 100)
        intent = stripe.PaymentIntent.create(
            amount=amount_cents,
            currency="usd",
            metadata={"order_id": str(order.id), "user_id": str(request.user.id)},
            automatic_payment_methods={"enabled": True},
        )

        Payment.objects.update_or_create(
            order=order,
            defaults={
                "stripe_payment_intent_id": intent.id,
                "amount": order.total,
                "currency": "usd",
                "status": "pending",
            }
        )

        return Response({"client_secret": intent.client_secret, "payment_intent_id": intent.id})

@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get("HTTP_STRIPE_SIGNATURE", "")
    try:
        event = stripe.Webhook.construct_event(payload, sig_header, settings.STRIPE_WEBHOOK_SECRET)
    except (ValueError, stripe.error.SignatureVerificationError):
        return HttpResponse(status=400)

    if event["type"] == "payment_intent.succeeded":
        pi = event["data"]["object"]
        try:
            payment = Payment.objects.get(stripe_payment_intent_id=pi["id"])
            payment.status = "succeeded"
            payment.stripe_charge_id = pi.get("latest_charge", "")
            payment.payment_method_type = pi.get("payment_method_types", [""])[0]
            payment.save()
            payment.order.status = "confirmed"
            payment.order.save()
        except Payment.DoesNotExist:
            pass

    elif event["type"] == "payment_intent.payment_failed":
        pi = event["data"]["object"]
        try:
            payment = Payment.objects.get(stripe_payment_intent_id=pi["id"])
            payment.status = "failed"
            payment.failure_reason = pi.get("last_payment_error", {}).get("message", "")
            payment.save()
        except Payment.DoesNotExist:
            pass

    return HttpResponse(status=200)
