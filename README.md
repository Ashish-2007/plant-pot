# Plant Pot Store

A simple beginner project: HTML, CSS, JavaScript, Python Flask and MySQL.

## How to run

1. Install Python and MySQL.
2. Install the libraries:  `pip install -r requirements.txt`
3. Create the database:  `mysql -u root -p < database.sql`
4. Open `app.py` and change `your_password` in `get_db()` to your MySQL password.
5. Start the site:  `python app.py`
6. Open http://127.0.0.1:5000 in your browser.

## Files

| File | What it does |
|------|--------------|
| `app.py` | Flask backend: pages, cart, contact form, database connection |
| `database.sql` | Creates the MySQL tables and adds 8 plant pots |
| `templates/base.html` | Common layout (title + navigation bar) used by every page |
| `templates/home.html` | Welcome message and 3 products |
| `templates/products.html` | All products and the search box |
| `templates/cart.html` | Cart table, remove button and total |
| `templates/contact.html` | Contact form |
| `static/style.css` | Simple styling (white background, green headings) |
| `static/script.js` | Two small JavaScript checks |
| `static/images/` | Pot pictures (replace with your own photos if you like) |

## How the code works

**Database (MySQL).** `products` stores name, price and image file name. `messages` stores what people send on the contact page.

**Flask (`app.py`).** Each `@app.route(...)` is a web address:
- `/` gets 3 products from MySQL and shows `home.html`.
- `/products` gets products whose name matches the search text (`LIKE`). If the search box is empty, all products are shown.
- `/add/<id>` adds a product to the cart, `/remove/<id>` removes it. Both then go to `/cart`.
- `/cart` reads the cart, looks up each product in MySQL, and calculates the total.
- `/contact` shows the form (GET) and saves the message to MySQL (POST).

**Cart.** The cart is kept in Flask's `session` (stored in the browser cookie) as a dictionary like `{"1": 2, "4": 1}`, meaning product 1 twice and product 4 once. No login is needed.

**Templates.** `{% extends "base.html" %}` reuses the navigation bar. `{% for p in products %}` loops over products; `{{ p.name }}` prints a value.

**JavaScript.** `confirmRemove()` asks "are you sure?" before removing a cart item. `checkContactForm()` stops the form from being sent if a field is empty.

## Easy changes to try
- Add a product: `INSERT INTO products (name, price, image) VALUES ('My Pot', 200, 'pot1.svg');`
- Change heading colour: edit `h1, h2, h3` in `style.css`.
- Use your own photos: put them in `static/images/` and update the `image` column.

## Possible improvements (to mention in interviews)
- Add user login, quantity +/- buttons, an order checkout page.
