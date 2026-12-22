*** Settings ***
Documentation       Robot Framework UI Tests for SauceDemo using POM Resource (https://www.saucedemo.com)
Resource            ../../resources/saucedemo_page.resource
Test Setup          Open Clean Headless Chrome    ${SAUCEDEMO_URL}
Test Teardown       Close All Browsers

*** Test Cases ***
SauceDemo — Standard User Login & Add to Cart (POM)
    [Documentation]
    ...    test_id: TC-01
    ...    short_name: SauceDemo Login & Cart
    ...    site: SauceDemo
    ...    base_url: https://www.saucedemo.com/
    ...    url: https://www.saucedemo.com/
    ...    category: E-COMMERCE
    ...    checks: Uses Robot POM resource keywords to log in with standard_user, add 'Sauce Labs Backpack' to the shopping cart, and confirm cart badge and item.
    ...    why: Validates the core revenue-critical authentication and add-to-cart e-commerce journey with reusable POM keywords.
    [Tags]    TC-01    SauceDemo    e-commerce    pom
    Login To SauceDemo    standard_user    secret_sauce
    Verify Inventory Page Loaded
    Add Product To Cart By Slug    sauce-labs-backpack
    Verify Cart Badge Count    1
    Open Shopping Cart
    Element Text Should Be    css:.cart_item .inventory_item_name    Sauce Labs Backpack

SauceDemo — Locked-Out User Login Rejection
    [Documentation]
    ...    test_id: TC-02
    ...    short_name: SauceDemo Locked User
    ...    site: SauceDemo
    ...    base_url: https://www.saucedemo.com/
    ...    url: https://www.saucedemo.com/
    ...    category: NEGATIVE
    ...    checks: Attempts to authenticate with locked_out_user and confirms access is denied while displaying the expected account lock error message.
    ...    why: Confirms access-control enforcement and clear user-facing error handling for suspended accounts.
    [Tags]    TC-02    SauceDemo    negative    pom
    Login To SauceDemo    locked_out_user    secret_sauce
    Wait Until Element Is Visible    ${SD_ERROR_BANNER}
    Element Should Contain    ${SD_ERROR_BANNER}    Sorry, this user has been locked out.
    Location Should Be    ${SAUCEDEMO_URL}

SauceDemo — Unauthorized Direct URL Access Rejection
    [Documentation]
    ...    test_id: TC-05
    ...    short_name: SauceDemo Unauth Access
    ...    site: SauceDemo
    ...    base_url: https://www.saucedemo.com/
    ...    url: https://www.saucedemo.com/inventory.html
    ...    category: NEGATIVE
    ...    checks: Navigates directly to /inventory.html without logging in and confirms the app redirects back to the login page with an explicit authentication-required error.
    ...    why: Verifies route-level access control so protected product inventory cannot be bypassed via direct URL.
    [Tags]    TC-05    SauceDemo    negative    pom
    Go To    ${SAUCEDEMO_URL}inventory.html
    Wait Until Element Is Visible    ${SD_ERROR_BANNER}
    Location Should Be    ${SAUCEDEMO_URL}
    Element Should Contain    ${SD_ERROR_BANNER}    You can only access '/inventory.html' when you are logged in.
    Element Should Be Visible    ${SD_LOGIN_BTN}

SauceDemo — Multi-Item E2E Checkout & Price Calculation (POM)
    [Documentation]
    ...    test_id: TC-07
    ...    short_name: SauceDemo E2E Checkout
    ...    site: SauceDemo
    ...    base_url: https://www.saucedemo.com/
    ...    url: https://www.saucedemo.com/checkout-complete.html
    ...    category: E-COMMERCE
    ...    checks: Executes full E2E checkout via POM resource keywords (Login -> Add 2 items -> Cart -> Checkout Info -> Subtotal + Tax = Grand Total verification -> Order Confirmation).
    ...    why: Verifies revenue-critical checkout arithmetic and end-to-end transaction completion across reusable POM keywords.
    [Tags]    TC-07    SauceDemo    e-commerce    pom
    Login To SauceDemo    standard_user    secret_sauce
    Verify Inventory Page Loaded
    Add Product To Cart By Slug    sauce-labs-backpack
    Add Product To Cart By Slug    sauce-labs-bike-light
    Verify Cart Badge Count    2
    Open Shopping Cart
    Proceed To Checkout And Fill Info    Alex    QA-Analyst    20170
    Verify Checkout Price Calculation And Complete Order    39.98
