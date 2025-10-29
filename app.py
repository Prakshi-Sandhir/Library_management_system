from flask import Flask, render_template, request, redirect, url_for, session , flash
import database 
app = Flask(__name__)
app.secret_key = "your_secret_key"

# ---------- Authentication ----------
@app.route("/")
def home():
    return redirect(url_for("dashboard"))

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        # Handle signup form
        user_name=request.form.get("Name")
        email_id=request.form.get("email")
        phn_no=request.form.get("Phone Number")
        Pass=request.form.get("Password")
        database.insert_user(user_name,Pass,phn_no,email_id)
        return redirect(url_for("login"))
    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        print("hi")
        email_address=request.form.get("Email_add")
        password=request.form.get("password")
        ret=database.check_user(email_address,password)
        if ret==True:
            session["email"] = email_address
            return redirect(url_for("dashboard"))
        else:
            return render_template("signup.html")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ---------- Dashboard ----------
@app.route("/dashboard")
def dashboard():
    if 'email' not in session:
        return redirect(url_for('login'))  
    user_email = session['email']
    user_info=database.get_user(user_email) 
    session["user_id"]=str(user_info["_id"])

    top_book=database.top_3_books()
    burrowed=database.burrowed_books(session["user_id"])
    #hello suar
    
    return render_template("dashboard.html",user_info= user_info,top_book= top_book,burrowed=burrowed)

# ---------- Books ----------
@app.route("/books")
def books():
    query = request.args.get("query", "")
    results = database.search_book(query)
    return render_template("books.html", results=results, query=query)

@app.route("/search_category", methods=["POST"])
def search_category():
    categories = request.form.getlist("categories")
    category= database.search_by_category(categories)
    print(categories)
    return render_template("books.html",results=category, query=categories)

@app.route("/books/<book_id>")
def book_detail(book_id):
    details= database.book_details(book_id)
    print(book_id)
    return render_template("book.html",details=details)

# ---------- Borrow & Return ----------
@app.route("/borrow/<book_id>")
def borrow_book(book_id):
    bur_details=database.burrow_details(book_id,session["user_id"])
    if bur_details == False:
        flash("Book Already Burrowed!!",category="error")
    else:
        flash("Book  Burrowed!!",category="success")
    return redirect(url_for("dashboard"))

@app.route("/return/<book_id>")
def return_book(book_id):
    return_books=database.return_book(book_id,session["user_id"])
    flash("Book Returned!!",category="success")
    return redirect(url_for("dashboard"))

if __name__ == "__main__":
    app.run(debug=True)
