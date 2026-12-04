# AI-Generated Test Cases

As a Senior QA Automation Engineer, I have analyzed the User Authentication requirements for `https://www.saucedemo.com/` and designed a robust suite of Positive and Negative test cases suitable for manual execution or automation scripting (e.g., Selenium/Playwright).

---

### **Test Case Summary**
* **Feature:** User Authentication (Login Module)
* **Target URL:** `https://www.saucedemo.com/`

---

### **Positive Test Cases**

#### **TC_001**
* **Scenario Type:** Positive
* **Title:** Verify successful login with valid standard credentials
* **Preconditions:** 
  1. Browser is open.
  2. User is on the SauceDemo login page (`https://www.saucedemo.com/`).
* **Test Steps:**
  1. Locate the Username field and enter a valid username.
  2. Locate the Password field and enter the corresponding valid password.
  3. Click on the "Login" button.
* **Test Data:** 
  * Username: `standard_user`
  * Password: `secret_sauce`
* **Expected Result:** 
  * User is successfully authenticated.
  * User is redirected to the inventory dashboard (`https://www.saucedemo.com/inventory.html`).
  * The inventory products list and shopping cart icon are visible.

---

### **Negative Test Cases**

#### **TC_002**
* **Scenario Type:** Negative
* **Title:** Verify login failure for a locked-out user
* **Preconditions:** 
  1. Browser is open.
  2. User is on the SauceDemo login page.
* **Test Steps:**
  1. Locate the Username field and enter the locked-out username.
  2. Locate the Password field and enter the valid password.
  3. Click on the "Login" button.
* **Test Data:** 
  * Username: `locked_out_user`
  * Password: `secret_sauce`
* **Expected Result:** 
  * Authentication fails.
  * User remains on the login page.
  * An error message is displayed: `Epic sadface: Sorry, this user has been locked out.`


#### **TC_003**
* **Scenario Type:** Negative
* **Title:** Verify login failure with an invalid username
* **Preconditions:** 
  1. Browser is open.
  2. User is on the SauceDemo login page.
* **Test Steps:**
  1. Locate the Username field and enter an invalid/unregistered username.
  2. Locate the Password field and enter a valid password.
  3. Click on the "Login" button.
* **Test Data:** 
  * Username: `invalid_user_123`
  * Password: `secret_sauce`
* **Expected Result:** 
  * Authentication fails.
  * User remains on the login page.
  * An error message is displayed: `Epic sadface: Username and password do not match any user in this service`


#### **TC_004**
* **Scenario Type:** Negative
* **Title:** Verify login failure with an invalid password
* **Preconditions:** 
  1. Browser is open.
  2. User is on the SauceDemo login page.
* **Test Steps:**
  1. Locate the Username field and enter a valid username.
  2. Locate the Password field and enter an incorrect password.
  3. Click on the "Login" button.
* **Test Data:** 
  * Username: `standard_user`
  * Password: `wrong_password`
* **Expected Result:** 
  * Authentication fails.
  * User remains on the login page.
  * An error message is displayed: `Epic sadface: Username and password do not match any user in this service`


#### **TC_005**
* **Scenario Type:** Negative
* **Title:** Verify client-side validation when both username and password fields are empty
* **Preconditions:** 
  1. Browser is open.
  2. User is on the SauceDemo login page.
* **Test Steps:**
  1. Leave the Username field empty.
  2. Leave the Password field empty.
  3. Click on the "Login" button.
* **Test Data:** 
  * Username: `[Blank]`
  * Password: `[Blank]`
* **Expected Result:** 
  * Page does not crash or submit.
  * Client-side validation triggers an error message: `Epic sadface: Username is required`
  * Error state indicators (e.g., red borders/icons) appear on the input fields.


#### **TC_006**
* **Scenario Type:** Negative
* **Title:** Verify client-side validation when the password field is empty
* **Preconditions:** 
  1. Browser is open.
  2. User is on the SauceDemo login page.
* **Test Steps:**
  1. Enter a valid username in the Username field.
  2. Leave the Password field empty.
  3. Click on the "Login" button.
* **Test Data:** 
  * Username: `standard_user`
  * Password: `[Blank]`
* **Expected Result:** 
  * Page does not crash or submit.
  * Client-side validation triggers an error message: `Epic sadface: Password is required`


#### **TC_007**
* **Scenario Type:** Negative
* **Title:** Verify client-side validation when the username field is empty
* **Preconditions:** 
  1. Browser is open.
  2. User is on the SauceDemo login page.
* **Test Steps:**
  1. Leave the Username field empty.
  2. Enter a valid password in the Password field.
  3. Click on the "Login" button.
* **Test Data:** 
  * Username: `[Blank]`
  * Password: `secret_sauce`
* **Expected Result:** 
  * Page does not crash or submit.
  * Client-side validation triggers an error message: `Epic sadface: Username is required`