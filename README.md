# Cartify

Cartify is a Django-based e-commerce web application that provides a complete shopping experience for users and administrators. The project includes user authentication, product browsing, a shopping cart, wishlist support, order management, and payment-related flows.

## Features

- User registration, login, and profile management
- Product listing and detail views
- Shopping cart and wishlist functionality
- Order placement and order tracking
- Admin dashboard for managing orders
- OTP-based password reset and verification
- Responsive templates with custom styling

## Tech Stack

- Python
- Django
- PostgreSQL
- HTML, CSS, Bootstrap-style templates

## Project Structure

- apps/accounts: user accounts and authentication
- apps/products: product catalog and wishlist
- apps/cart: shopping cart logic
- apps/orders: order processing
- apps/payments: payment handling
- apps/dashboard: dashboard views

## Installation

1. Clone the repository

   ```bash
   git clone <your-repository-url>
   cd ecommerce_project
   ```

2. Create and activate a virtual environment

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. Install dependencies

   ```bash
   pip install -r requirements.txt
   ```

4. Configure the database
   - Update the database settings in `ecommerce_project/settings.py` if needed.
   - Create the PostgreSQL database and apply migrations.

5. Run the development server
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

## Usage

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## Notes

This project is intended for learning and demonstration purposes and can be expanded with additional e-commerce features such as payment gateway integration, product reviews, and inventory management.
