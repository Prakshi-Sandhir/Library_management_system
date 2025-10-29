# 📚 Library Management System (Flask + MongoDB)

A simple yet functional **Library Management System** built using **Flask**, **MongoDB**, and **HTML/CSS**, allowing users to sign up, log in, browse available books, borrow and return books, and view their personalized dashboard.  

---

## 🚀 Features

### 👤 User Authentication
- **Sign Up**: Register with your name, email, phone number, and password.  
- **Login/Logout**: Secure session-based authentication.  

### 📊 Dashboard
- Displays **user profile information**.  
- Shows **Top 3 borrowed books** and **books currently borrowed** by the user.  
- Provides quick access to **borrow** or **return** books.  

### 📚 Book Management
- View all books in the library collection.  
- **Search books** by name or keyword.  
- **Filter books** by category or genre.  
- Access **detailed book pages** for additional information.  

### 🔄 Borrow & Return
- Borrow a book directly from its details page.  
- Return borrowed books easily through the dashboard.  
- Flash messages to notify successful or duplicate actions.  

---

## 🖼️ Screenshots
<img width="2000" height="1414" alt="3" src="https://github.com/user-attachments/assets/bbf44c0e-adf4-4105-b067-5a231dd4d49a" />
<img width="2000" height="1414" alt="1" src="https://github.com/user-attachments/assets/34b5f7d5-c760-47bd-9c21-1fda90d1d47d" />
<img width="2000" height="1414" alt="2" src="https://github.com/user-attachments/assets/df9c30c3-5fbd-4811-ab19-84774617cef7" />




---

## 🧩 Tech Stack

| Layer | Technology Used |
|-------|------------------|
| **Frontend** | HTML5, CSS3, Bootstrap / Tailwind (optional styling) |
| **Backend** | Flask (Python) |
| **Database** | MongoDB Atlas (Cloud Database) |
| **Session Management** | Flask Session |
| **Templating Engine** | Jinja2 |
| **Hosting (Optional)** | Render / PythonAnywhere / Localhost |

---

## 🗂️ Project Structure

```
Library-System/
│
├── app.py                # Main Flask application
├── database.py           # MongoDB database operations
├── templates/
│   ├── signup.html
│   ├── login.html
│   ├── dashboard.html
│   ├── books.html
│   └── book.html
├── static/
│   ├── css/
│   ├── images/
│   └── js/
└── README.md
```

---

## 🧠 How It Works

1. User registers and logs in.  
2. Flask stores session data for authentication.  
3. MongoDB stores all user and book-related information.  
4. Dashboard dynamically fetches top and borrowed books using queries.  
5. Borrow/Return operations update MongoDB collections instantly.  

---

**Developed with ❤️ using Flask and MongoDB.**
