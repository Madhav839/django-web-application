# Nutrition App

## Description
This is a Django-based web application designed for a nutrition store. It allows users to browse, select, and purchase a variety of nutrition products including protein powders, creatine, mass gainers, multivitamins, and more. The app provides a user-friendly interface for managing products, shopping carts, and orders, making it easy for customers to find and buy the nutrition supplements they need.

## Features
- **Product Catalog**: Browse a wide range of nutrition products with detailed descriptions and images.
- **Shopping Cart**: Add products to a cart, update quantities, and manage items before checkout.
- **Order Management**: Place orders and track them through the system.
- **User-Friendly Templates**: Responsive templates for homepage, product shop, cart, contact us, FAQ, privacy policy, return policy, terms and conditions, and protein calculator.
- **Media Handling**: Support for product images and static files like banners, videos, and promotional content.
- **Database Integration**: Uses SQLite for storing product, cart, order, and user data.
- **Admin Panel**: Django admin interface for managing products and orders.

## Tech Stack
- **Backend**: Django (Python web framework)
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Custom CSS with responsive design
- **Media**: Image and video handling for products and static content

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd nutrition_app
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run database migrations:
   ```
   python manage.py migrate
   ```

5. Create a superuser (for admin access):
   ```
   python manage.py createsuperuser
   ```

6. Start the development server:
   ```
   python manage.py runserver
   ```

7. Open your browser and navigate to `http://127.0.0.1:8000/` to view the app.

## Usage
- **Homepage**: View featured products and navigate to different sections.
- **Shop**: Browse products by category or goal (e.g., muscle gain, weight loss).
- **Cart**: Add products, update quantities, and proceed to checkout.
- **Orders**: View and manage your orders.
- **Admin**: Access `/admin/` to manage products, categories, and orders.

## Project Structure
- `nutrition_app/`: Main Django project settings and configuration.
- `products/`: App for handling products, carts, orders, and related functionality.
- `templates/`: HTML templates for various pages.
- `static/`: Static files like CSS, images, and videos.
- `media/`: User-uploaded media files (e.g., product images).
- `manage.py`: Django management script.

## Contributing
1. Fork the repository.
2. Create a new branch for your feature.
3. Make your changes and test them.
4. Submit a pull request.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Contact
For questions or support, please contact [your-email@example.com].
