from flask import Flask, render_template, request, redirect, session, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "plant-pot-secret"   # needed for the cart (session) and flash messages


# ---------- Database connection ----------
# Change the password to your own MySQL password
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="plant_pot_store"
    )


# ---------- Home page ----------
@app.route("/")
def home():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products LIMIT 3")   # only 3 products on home page
    products = cursor.fetchall()
    db.close()
    return render_template("home.html", products=products)


# ---------- Products page (with search) ----------
@app.route("/products")
def products():
    search = request.args.get("search", "")   # text typed in the search box

    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE name LIKE %s", ("%" + search + "%",))
    products = cursor.fetchall()
    db.close()
    return render_template("products.html", products=products, search=search)


# ---------- Cart page ----------
# The cart is stored in the session like this:  {"1": 2, "4": 1}
# which means: product id 1 (2 pieces), product id 4 (1 piece)
@app.route("/cart")
def cart():
    cart = session.get("cart", {})
    items = []
    total = 0

    db = get_db()
    cursor = db.cursor(dictionary=True)
    for product_id, quantity in cart.items():
        cursor.execute("SELECT * FROM products WHERE id = %s", (product_id,))
        product = cursor.fetchone()
        if product:
            product["quantity"] = quantity
            product["subtotal"] = product["price"] * quantity
            total = total + product["subtotal"]
            items.append(product)
    db.close()

    return render_template("cart.html", items=items, total=total)


@app.route("/add/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    cart = session.get("cart", {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1   # add 1 more piece
    session["cart"] = cart
    return redirect("/cart")


@app.route("/remove/<int:product_id>", methods=["POST"])
def remove_from_cart(product_id):
    cart = session.get("cart", {})
    cart.pop(str(product_id), None)    # delete the product from the cart
    session["cart"] = cart
    return redirect("/cart")


# ---------- Contact page ----------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO messages (name, email, message) VALUES (%s, %s, %s)",
            (name, email, message)
        )
        db.commit()
        db.close()

        flash("Thank you! Your message has been sent.")
        return redirect("/contact")

    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)
