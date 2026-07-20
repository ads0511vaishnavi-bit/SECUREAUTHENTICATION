# Secure Authentication System

A robust, enterprise-grade authentication system designed to provide secure user registration, cryptographic login protection, and cryptographically signed session management. This project was developed to fulfill the first-year last semester internship requirements.

---

## 🚀 Key Features

- **Secure Authentication System:** Implements user identity validation using cryptographically secured access workflows.
- **JWT Session Management:** Generates secure JSON Web Tokens (JWT) to establish state-independent, high-security authorization sessions[cite: 3, 6].
- **Cryptographic Password Salting:** Protects user credentials by hashing passwords using the industry-standard **Bcrypt** derivation function before persisting them[cite: 5, 6].
- **Modular Blueprint Architecture:** Structured completely with modular **Flask Blueprints** separating authentication endpoints from user workspace areas[cite: 2].
- **Aesthetic Pastel Purple Interface:** A premium, modern web frontend styled with responsive glassmorphism, soft lavender accents, and custom input fields.

---

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Web Framework:** Flask (WSGI Server framework)[cite: 6]
- **Token Authorization:** PyJWT[cite: 6]
- **Encryption Engine:** Flask-Bcrypt[cite: 6]
- **ORM & Database Wrapper:** Flask-SQLAlchemy[cite: 6]
- **Database System:** PostgreSQL (Fully compatible; currently configured with a localized SQLite workspace snapshot)[cite: 3]

---

## 📂 Project Structure

```text
SecureAuthenticationSystem/
├── app.py                # Main application initialization and Blueprint router setup
├── config.py             # Global environmental configurations and token expiration rules
├── database.py           # Core extension instances for SQLAlchemy and Bcrypt wrappers
├── models.py             # Database user schemas, cryptographic setters, and validation models
├── .env                  # Environment variable configuration holding system secret keys
├── requirements.txt      # Comprehensive list of mandatory core python dependencies
│
├── routes/               # Modular controller blueprints for endpoints
│   ├── auth.py           # Handles register endpoints, login validation, and token issuance
│   └── user.py           # Handles secure dashboard panel delivery logic
│
└── templates/            # Modern visual frontend views (Premium Pastel Purple Theme)
    ├── login.html        # Clean, modern user login layout with soft layout details
    ├── register.html     # Secure signup panel with strict validation elements
    └── dashboard.html    # Logged-in session workspace showing cryptographically valid state 