# Payment-Intergration-POC
This POC contains UPI redirect POC

## About this Project
This Project demonstrates the use of payment integration in a project

**PROS**
- This is direct bank-to-bank UPI
- No Gateway
- No transaction fee
- No setup cose

**CONS**
- No cards payment
- No auto webhooks
- No subscriptions
- No Refund API

**We can use this at MVP stage**
**For beta use Razorpay UPI**
**For SaaS use stripe subscriptions**

## How Payment Flow Works
- User clicks Pay with UPI
- Phone opens Google Pay / PhonePe / Paytm
- User completes payment
- You verify manually OR
- User submits transaction ID (optional next step)

## Optional: Transaction Confirmation Form
- A form for transaction ID
- Admin marks is_paid = True
- Simple & common for free gateways