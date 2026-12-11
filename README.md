# 🧪 HR Management Automation Testing Framework

## 📌 Project Overview

This project is an end-to-end **Automation Testing Framework** built using **Selenium, Python, PyTest, and Page Object Model (POM)** to test an HR Management Web Application.

The framework automates key user workflows such as:

* Login functionality
* User creation
* Admin user validation
* Navigation and UI validations
* Forgot password functionality

---

## 🎯 Objective

The goal of this project is to:

* Automate functional test cases of HR Management system
* Build a scalable and maintainable automation framework
* Demonstrate real-world automation practices for interview readiness

---

## 🛠️ Tech Stack

| Technology              | Usage                    |
| ----------------------- | ------------------------ |
| Python                  | Programming language     |
| Selenium WebDriver      | Browser automation       |
| PyTest                  | Test execution framework |
| Page Object Model (POM) | Design pattern           |
| PyTest-HTML             | HTML reporting           |
| Allure (Optional)       | Advanced reporting       |
| Logging                 | Debugging & tracking     |
| Excel (Data Driven)     | Test data handling       |

---

## 📁 Project Structure

```
Project_2_HR_management/
│
├── pages/                 # Page Object classes
│   ├── base_page.py
│   ├── login_page.py
│   ├── dashboard_page.py
│   ├── admin_page.py
│   ├── pim_page.py
│   ├── leave_page.py
│   ├── my_info_page.py
│   └── forgot_password_page.py
│
├── tests/                 # Test scripts
│   ├── test_login.py
│   ├── test_admin.py
│   ├── test_menu.py
│   └── test_forgot_password.py
│
├── utils/                 # Utility functions
│   ├── wait_utils.py
│   ├── driver_factory.py
│   ├── screenshot_helper.py
│
├── testdata/              # Test data files
│   └── login.xlsx
│
├── logs/                  # Execution logs
├── screenshots/           # Failure screenshots
├── reports/               # HTML reports
│
├── conftest.py            # PyTest fixtures
├── requirements.txt
└── README.md
```

---

## 🚀 Setup Instructions

### 1️⃣ Clone the Repository

```
git clone <your-repo-link>
cd Project_2_HR_management
```

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Running Tests

### Run all tests:

```
pytest
```

### Run specific test:

```
pytest tests/test_admin.py
```

### Run with verbose:

```
pytest -v
```

---

## 📊 HTML Reporting

### Generate HTML Report:

```
pytest --html=reports/report.html --self-contained-html
```

### Open Report:

* Navigate to `reports/`
* Open `report.html` in browser

---

## 📈 Allure Reporting (Advanced)

### Install:

```
pip install allure-pytest
```

### Run tests:

```
pytest --alluredir=allure-results
```

### Generate report:

```
allure serve allure-results
```

---

## 🧪 Test Scenarios Covered

### ✅ Login Module

* Valid login
* Invalid login
* UI validations

### ✅ Admin Module

* Add new user
* Search user
* Validate user in list
* Logout functionality

### ✅ Forgot Password

* Reset password flow

### ✅ Navigation & UI

* Menu validations
* Page redirections

---

## 🧱 Framework Design

### 🔹 Page Object Model (POM)

Each page has:

* Locators
* Methods (actions)

Example:

```
LoginPage → login()
AdminPage → search_user(), click_search()
```

---

### 🔹 BasePage

Common reusable components:

* Driver initialization
* Wait utilities
* Logging

---

### 🔹 Wait Handling

Explicit waits implemented using:

* WebDriverWait
* Expected Conditions

---

### 🔹 Logging

Logs are captured for:

* Test steps
* Failures
* Debugging

---

### 🔹 Exception Handling

Handled scenarios:

* StaleElementReferenceException
* Element not found
* Timeout issues

---

## 🧠 Key Features

✔ Scalable framework
✔ Reusable components
✔ Clean separation of concerns
✔ Robust wait handling
✔ Retry logic for flaky elements
✔ Screenshot capture on failure
✔ HTML & Allure reporting

---

## ⚠️ Common Issues & Fixes

### 🔸 Stale Element Exception

Handled using retry logic and re-fetching elements

### 🔸 Empty Results

Ensure:

* Correct locator
* Proper wait after actions

### 🔸 Element Not Found

* Validate XPath
* Use explicit waits

---

## 🧠 Interview Highlights

* Demonstrates real-time automation framework
* Uses industry-standard design (POM)
* Handles dynamic elements and exceptions
* Includes reporting and logging

---

## 📌 Future Enhancements

* CI/CD integration (Jenkins)
* Parallel execution
* Docker support
* API testing integration
* Dashboard reporting

---

## 👩‍💻 Author

Shrinidhi MS

---

## ⭐ Conclusion

This project demonstrates a complete automation framework with real-world practices, suitable for interview discussions and practical implementation.

---

