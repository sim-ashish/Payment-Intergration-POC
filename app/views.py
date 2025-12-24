# payments/views.py
import qrcode
import base64
from io import BytesIO

from django.shortcuts import render

from app.models import Payment

def pay(request: object) -> object:
    """View to generate UPI payment link and QR code.
    UPI Link Format -> upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=INR
    Arguments:
        request: Django HttpRequest object.
    Returns:
        HttpResponse with rendered payment page.
    """
    amount = 199  # example amount
    upi_id = "yourupi@bank"
    name = "My Django App"

    upi_link = (
        f"upi://pay?pa={upi_id}&pn={name}"
        f"&am={amount}&cu=INR"
    )

    # Generate QR code
    qr = qrcode.make(upi_link)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    qr_base64 = base64.b64encode(buffer.getvalue()).decode()

    return render(request, "payments/pay.html", {
        "upi_link": upi_link,
        "qr_code": qr_base64,
        "amount": amount
    })
