<div align="center">

# 🛍️ ShopForge

### Enterprise E-Commerce Platform

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-5.0-092E20?style=for-the-badge&logo=django&logoColor=white)](https://djangoproject.com)
[![DRF](https://img.shields.io/badge/DRF-3.15-A30000?style=for-the-badge&logo=django&logoColor=white)](https://django-rest-framework.org)
[![Stripe](https://img.shields.io/badge/Stripe-Payments-008CDD?style=for-the-badge&logo=stripe&logoColor=white)](https://stripe.com)
[![Elasticsearch](https://img.shields.io/badge/Elasticsearch-8.13-005571?style=for-the-badge&logo=elasticsearch&logoColor=white)](https://elastic.co)
[![Celery](https://img.shields.io/badge/Celery-5.4-37814A?style=for-the-badge)](https://celeryproject.org)

**A production-ready Django e-commerce backend with Stripe payment processing, Elasticsearch product search, real-time order tracking, Celery async jobs, and auto-generated OpenAPI docs.**

</div>

---

## ✨ Features

- 💳 **Stripe Payments** — PaymentIntent flow with webhook verification for payment confirmation
- 🔍 **Elasticsearch Search** — Full-text product search with faceted filtering by category, price, tags
- 📦 **Order Management** — Full order lifecycle: pending → confirmed → shipped → delivered
- 👤 **Custom User Model** — UUID primary keys, Stripe customer binding, vendor roles
- 🧾 **Auto API Docs** — drf-spectacular generates OpenAPI 3.0 schema + Swagger UI
- ⚙️ **Celery Tasks** — Async order confirmation emails, inventory alerts, report generation
- 🐳 **Docker Compose** — API + Worker + PostgreSQL + Redis + Elasticsearch in one command
- 🔒 **JWT Auth** — djangorestframework-simplejwt with refresh token rotation

## 🏗️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | Django 5.0 + DRF 3.15 |
| Database | PostgreSQL 16 |
| Cache/Queue | Redis 7 + Celery 5.4 |
| Search | Elasticsearch 8.13 |
| Payments | Stripe (PaymentIntents + Webhooks) |
| Auth | JWT (simplejwt) |
| Docs | drf-spectacular (OpenAPI 3.0) |
| Deployment | Docker + Gunicorn 4 workers |

## 🚀 Quick Start

```bash
git clone https://github.com/Sriruthuhasa/shopforge-ecommerce.git
cd shopforge-ecommerce
cp .env.example .env
# Set STRIPE_SECRET_KEY in .env
docker compose up -d
# Docs at http://localhost:8002/api/docs/
```

## 💳 Payment Flow

```
1. POST /api/payments/orders/{id}/pay/   → Creates Stripe PaymentIntent → returns client_secret
2. Frontend confirms payment via Stripe.js
3. Stripe sends webhook to /api/webhooks/stripe/
4. Order status → "confirmed", Payment status → "succeeded"
```

## 📦 Data Models

- **User** — UUID PK, email auth, Stripe customer ID, vendor flag
- **Product** — SKU, stock, categories, images, reviews, discount pricing, SEO meta
- **Order** — Status lifecycle, line items, shipping address snapshot, tracking
- **Payment** — PaymentIntent binding, charge ID, refund tracking

## 📄 License

MIT License
