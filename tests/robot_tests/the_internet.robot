*** Settings ***
Documentation       Robot Framework UI Tests for The Internet (https://the-internet.herokuapp.com)
Library             SeleniumLibrary
Test Teardown       Close All Browsers

*** Variables ***
${INTERNET_URL}     https://the-internet.herokuapp.com

*** Keywords ***
Open Clean Headless Chrome
    [Arguments]    ${url}
    ${options}=    Evaluate    sys.modules['selenium.webdriver'].ChromeOptions()    sys
    Call Method    ${options}    add_argument    --headless\=new
    Call Method    ${options}    add_argument    --window-size\=1440,900
    Call Method    ${options}    add_argument    --disable-gpu
    Call Method    ${options}    add_argument    --no-sandbox
    Open Browser    ${url}    chrome    options=${options}
    Set Selenium Timeout    20s

*** Test Cases ***
The Internet — Checkboxes State Toggle
    [Documentation]
    ...    test_id: TC-03
    ...    short_name: The Internet Checkboxes
    ...    site: The Internet
    ...    base_url: https://the-internet.herokuapp.com
    ...    url: https://the-internet.herokuapp.com/checkboxes
    ...    category: UI CONTROLS
    ...    checks: Navigates to /checkboxes, verifies default states (unchecked, checked), toggles both controls, and confirms updated DOM states.
    ...    why: Verifies interactive form input handling and reliable DOM state assertions.
    [Tags]    TC-03    TheInternet    ui-controls
    Open Clean Headless Chrome    ${INTERNET_URL}/checkboxes
    Wait Until Element Is Visible    css:h3
    Element Text Should Be    css:h3    Checkboxes
    Checkbox Should Not Be Selected    xpath:(//form[@id='checkboxes']/input[@type='checkbox'])[1]
    Checkbox Should Be Selected    xpath:(//form[@id='checkboxes']/input[@type='checkbox'])[2]
    Select Checkbox    xpath:(//form[@id='checkboxes']/input[@type='checkbox'])[1]
    Unselect Checkbox    xpath:(//form[@id='checkboxes']/input[@type='checkbox'])[2]
    Checkbox Should Be Selected    xpath:(//form[@id='checkboxes']/input[@type='checkbox'])[1]
    Checkbox Should Not Be Selected    xpath:(//form[@id='checkboxes']/input[@type='checkbox'])[2]

The Internet — Dynamic Loading Async Element
    [Documentation]
    ...    test_id: TC-04
    ...    short_name: The Internet Dynamic Load
    ...    site: The Internet
    ...    base_url: https://the-internet.herokuapp.com
    ...    url: https://the-internet.herokuapp.com/dynamic_loading/2
    ...    category: DYNAMIC UI
    ...    checks: Clicks Start on /dynamic_loading/2 and waits for the asynchronously rendered 'Hello World!' heading to become visible.
    ...    why: Demonstrates explicit wait synchronization for asynchronous UI rendering without hardcoded sleeps.
    [Tags]    TC-04    TheInternet    dynamic-ui
    Open Clean Headless Chrome    ${INTERNET_URL}/dynamic_loading/2
    Wait Until Element Is Visible    css:h3
    Element Should Contain    css:h3    Dynamically Loaded Page Elements
    Click Button    css:#start button
    Wait Until Element Is Visible    css:#finish h4    timeout=20s
    Element Text Should Be    css:#finish h4    Hello World!

The Internet — Invalid Form Authentication Rejection
    [Documentation]
    ...    test_id: TC-06
    ...    short_name: The Internet Invalid Login
    ...    site: The Internet
    ...    base_url: https://the-internet.herokuapp.com
    ...    url: https://the-internet.herokuapp.com/login
    ...    category: NEGATIVE
    ...    checks: Submits invalid username and password credentials on /login and confirms the user remains on the login page while displaying the expected error flash banner.
    ...    why: Confirms server-side credential rejection and clear error feedback against unauthorized login attempts.
    [Tags]    TC-06    TheInternet    negative
    Open Clean Headless Chrome    ${INTERNET_URL}/login
    Wait Until Element Is Visible    css:h2
    Element Text Should Be    css:h2    Login Page
    Input Text    id:username    invalid_user
    Input Text    id:password    wrong_password
    Click Button    css:button[type='submit']
    Wait Until Element Is Visible    id:flash
    Location Should Be    ${INTERNET_URL}/login
    Element Should Contain    id:flash    Your username is invalid!
