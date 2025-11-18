# Online Selling Perfume - Professional E-commerce Website

A professional, modern e-commerce website for selling perfumes built with Flask, HTML, CSS, and JavaScript.

## Features

- ✅ **User Authentication**: Login and Registration system
- ✅ **Shopping Cart**: Add, update, and remove items from cart
- ✅ **Product Display**: Beautiful product grid with hover effects
- ✅ **Responsive Design**: Works on all devices (mobile, tablet, desktop)
- ✅ **Smooth Transitions**: Professional animations and transitions
- ✅ **SQLite Database**: User and product data storage
- ✅ **Modern UI/UX**: Professional design with glassmorphism effects

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

The website will be available at `http://localhost:5000`

### 3. Database

The SQLite database (`perfume_shop.db`) will be automatically created when you first run the application.

## Project Structure

```
OLSP/
├── app.py                 # Flask application routes
├── models.py              # Database models and functions
├── requirements.txt       # Python dependencies
├── template/              # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── shop.html         # Shop page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── cart.html         # Shopping cart page
│   ├── about.html        # About us page
│   └── contact.html      # Contact page
└── static/               # Static files
    ├── style.css         # Stylesheet with transitions
    ├── script.js         # JavaScript for interactions
    └── *.png            # Product images
```

## Default Products

The database is automatically populated with 3 sample products:
1. **Lissio** - ₱750.00 / 50ml
2. **Hau Brall** - ₱765.00 / 50ml
3. **Branes** - ₱545.00 / 50ml

## Features Breakdown

### Navigation
- Sticky navigation bar with smooth transitions
- User authentication status display
- Shopping cart icon with item count badge
- Responsive mobile menu

### Authentication
- Secure login system with password hashing
- User registration
- Session management
- Protected cart functionality

### Shopping Cart
- Add items to cart (requires login)
- Update quantities
- Remove items
- Real-time cart count
- Total price calculation

### Design Features
- Glassmorphism effects
- Smooth hover transitions
- Fade-in animations
- Responsive grid layout
- Professional color scheme

## Notes

- Make sure the `Background (1).png` image is in the `static/` folder for the background to display
- Product images should be in the `static/` folder
- The database is created automatically on first run

## Technologies Used

- **Backend**: Python, Flask
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Security**: Werkzeug password hashing

---

© 2025 Online Selling Perfume. All rights reserved.


