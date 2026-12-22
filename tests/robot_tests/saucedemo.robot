*** Settings ***
Documentation       Robot Framework UI Tests for SauceDemo (https://www.saucedemo.com)
Library             SeleniumLibrary
Test Setup          Open Clean Headless Chrome    ${SAUCEDEMO_URL}
Test Teardown       Close All Browsers

*** Variables ***
${SAUCEDEMO_URL}    https://www.saucedemo.com/

*** Keywords ***
Open Clean Headless Chrome
    [Arguments]    ${url}
    ${options}=    Evaluate    sys.modules['selenium.webdriver'].ChromeOptions()    sys
    Call Method    ${options}    add_argument    --headless\=new
    Call Method    ${options}    add_argument    --window-size\=1440,900
    Call Method    ${options}    add_argument    --disable-gpu
    Call Method    ${options}    add_argument    --no-sandbox
    Open Browser    ${url}    chrome    options=${options}
    Set Selenium Timeout    15s

*** Test Cases ***
SauceDemo — Standard User Login & Add to Cart
    [Documentation]
    ...    test_id: TC-01
    ...    short_name: SauceDemo Login & Cart
    ...    site: SauceDemo
    ...    base_url: https://www.saucedemo.com/
    ...    url: https://www.saucedemo.com/
    ...    category: E-COMMERCE
    ...    checks: Logs in with standard_user, verifies navigation to the Products inventory page, adds 'Sauce Labs Backpack' to the shopping cart, and confirms the cart badge and item.
    ...    why: Validates the core revenue-critical authentication and add-to-cart e-commerce journey.
    [Tags]    TC-01    SauceDemo    e-commerce
    Wait Until Element Is Visible    id:user-name
    Input Text    id:user-name    standard_user
    Input Text    id:password    secret_sauce
    Click Button    id:login-button
    Wait Until Location Contains    /inventory.html
    Element Text Should Be    css:.title    Products
    Click Button    css:[data-test='add-to-cart-sauce-labs-backpack']
    Wait Until Element Is Visible    css:.shopping_cart_badge
    Element Text Should Be    css:.shopping_cart_badge    1
    Click Element    css:.shopping_cart_link
    Wait Until Location Contains    /cart.html
    Element Text Should Be    css:.inventory_item_name    Sauce Labs Backpack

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
    [Tags]    TC-02    SauceDemo    negative
    Wait Until Element Is Visible    id:user-name
    Input Text    id:user-name    locked_out_user
    Input Text    id:password    secret_sauce
    Click Button    id:login-button
    Wait Until Element Is Visible    css:[data-test='error']
    Element Should Contain    css:[data-test='error']    Sorry, this user has been locked out.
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
    [Tags]    TC-05    SauceDemo    negative
    Go To    ${SAUCEDEMO_URL}inventory.html
    Wait Until Element Is Visible    css:[data-test='error']
    Location Should Be    ${SAUCEDEMO_URL}
    Element Should Contain    css:[data-test='error']    You can only access '/inventory.html' when you are logged in.
    Element Should Be Visible    id:login-button
