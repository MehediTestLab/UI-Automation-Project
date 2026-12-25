*** Settings ***
Documentation       Robot Framework Page Object Resource for SauceDemo (https://www.saucedemo.com)
Library             SeleniumLibrary
Library             String

*** Variables ***
${SAUCEDEMO_URL}            https://www.saucedemo.com/
${SD_USERNAME_INPUT}        id:user-name
${SD_PASSWORD_INPUT}        id:password
${SD_LOGIN_BTN}             id:login-button
${SD_ERROR_BANNER}          css:[data-test='error']
${SD_PAGE_TITLE}            css:.title
${SD_CART_BADGE}            css:.shopping_cart_badge
${SD_CART_LINK}             css:.shopping_cart_link
${SD_CHECKOUT_BTN}          id:checkout
${SD_FIRST_NAME}            id:first-name
${SD_LAST_NAME}             id:last-name
${SD_POSTAL_CODE}           id:postal-code
${SD_CONTINUE_BTN}          id:continue
${SD_FINISH_BTN}            id:finish
${SD_SUBTOTAL_LABEL}        css:.summary_subtotal_label
${SD_TAX_LABEL}             css:.summary_tax_label
${SD_TOTAL_LABEL}           css:.summary_total_label
${SD_COMPLETE_HEADER}       css:.complete-header

*** Keywords ***
Open Clean Headless Chrome
    [Arguments]    ${url}    ${timeout}=15s
    ${options}=    Evaluate    sys.modules['selenium.webdriver'].ChromeOptions()    sys
    ${prefs}=    Create Dictionary    credentials_enable_service=${False}    profile.password_manager_enabled=${False}    profile.password_manager_leak_detection=${False}
    Call Method    ${options}    add_argument    --headless\=new
    Call Method    ${options}    add_argument    --window-size\=1440,900
    Call Method    ${options}    add_argument    --disable-gpu
    Call Method    ${options}    add_argument    --no-sandbox
    Call Method    ${options}    add_argument    --disable-dev-shm-usage
    Call Method    ${options}    add_experimental_option    prefs    ${prefs}
    Open Browser    ${url}    chrome    options=${options}
    Set Selenium Timeout    ${timeout}

Login To SauceDemo
    [Arguments]    ${username}    ${password}
    Wait Until Element Is Visible    ${SD_USERNAME_INPUT}
    Input Text    ${SD_USERNAME_INPUT}    ${username}
    Input Text    ${SD_PASSWORD_INPUT}    ${password}
    Click Button    ${SD_LOGIN_BTN}

Verify Inventory Page Loaded
    Wait Until Location Contains    /inventory.html
    Element Text Should Be    ${SD_PAGE_TITLE}    Products

Add Product To Cart By Slug
    [Arguments]    ${slug}
    Click Button    css:[data-test='add-to-cart-${slug}']

Verify Cart Badge Count
    [Arguments]    ${expected_count}
    Wait Until Element Is Visible    ${SD_CART_BADGE}
    Element Text Should Be    ${SD_CART_BADGE}    ${expected_count}

Open Shopping Cart
    Click Element    ${SD_CART_LINK}
    Wait Until Location Contains    /cart.html
    Element Text Should Be    ${SD_PAGE_TITLE}    Your Cart

Proceed To Checkout And Fill Info
    [Arguments]    ${first_name}    ${last_name}    ${postal_code}
    Click Button    ${SD_CHECKOUT_BTN}
    Wait Until Location Contains    /checkout-step-one.html
    Wait Until Element Is Visible    ${SD_FIRST_NAME}
    Click Element    ${SD_FIRST_NAME}
    Input Text    ${SD_FIRST_NAME}    ${first_name}    clear=${False}
    Click Element    ${SD_LAST_NAME}
    Input Text    ${SD_LAST_NAME}    ${last_name}    clear=${False}
    Click Element    ${SD_POSTAL_CODE}
    Input Text    ${SD_POSTAL_CODE}    ${postal_code}    clear=${False}
    Click Element    ${SD_CONTINUE_BTN}
    Wait Until Location Contains    /checkout-step-two.html

Extract Dollar Amount
    [Arguments]    ${label_text}
    ${matches}=    Get Regexp Matches    ${label_text}    \\$([0-9]+\\.[0-9]{2})    1
    ${amount}=    Convert To Number    ${matches}[0]
    RETURN    ${amount}

Verify Checkout Price Calculation And Complete Order
    [Arguments]    ${expected_subtotal}
    Wait Until Element Is Visible    ${SD_SUBTOTAL_LABEL}
    ${sub_text}=    Get Text    ${SD_SUBTOTAL_LABEL}
    ${tax_text}=    Get Text    ${SD_TAX_LABEL}
    ${tot_text}=    Get Text    ${SD_TOTAL_LABEL}
    ${subtotal}=    Extract Dollar Amount    ${sub_text}
    ${tax}=    Extract Dollar Amount    ${tax_text}
    ${total}=    Extract Dollar Amount    ${tot_text}
    Should Be Equal As Numbers    ${subtotal}    ${expected_subtotal}    precision=2
    Should Be True    ${tax} > 0
    ${expected_total}=    Evaluate    round(${subtotal} + ${tax}, 2)
    Should Be Equal As Numbers    ${total}    ${expected_total}    precision=2
    Click Button    ${SD_FINISH_BTN}
    Wait Until Location Contains    /checkout-complete.html
    Wait Until Element Is Visible    ${SD_COMPLETE_HEADER}
    Element Text Should Be    ${SD_COMPLETE_HEADER}    Thank you for your order!
