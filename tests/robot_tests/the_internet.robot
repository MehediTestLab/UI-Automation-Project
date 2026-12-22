*** Settings ***
Documentation       Robot Framework UI Tests for The Internet using POM Resource (https://the-internet.herokuapp.com)
Resource            ../../resources/the_internet_page.resource
Test Teardown       Close All Browsers

*** Test Cases ***
The Internet — Checkboxes State Toggle (POM)
    [Documentation]
    ...    test_id: TC-03
    ...    short_name: The Internet Checkboxes
    ...    site: The Internet
    ...    base_url: https://the-internet.herokuapp.com
    ...    url: https://the-internet.herokuapp.com/checkboxes
    ...    category: UI CONTROLS
    ...    checks: Navigates to /checkboxes via POM resource, verifies default states (unchecked, checked), toggles both controls, and confirms updated DOM states.
    ...    why: Verifies interactive form input handling and reliable DOM state assertions.
    [Tags]    TC-03    TheInternet    ui-controls    pom
    Open Internet Page In Headless Chrome    /checkboxes
    Wait Until Element Is Visible    css:h3
    Element Text Should Be    css:h3    Checkboxes
    Checkbox Should Not Be Selected    ${TI_CHECKBOX_1}
    Checkbox Should Be Selected    ${TI_CHECKBOX_2}
    Select Checkbox    ${TI_CHECKBOX_1}
    Unselect Checkbox    ${TI_CHECKBOX_2}
    Checkbox Should Be Selected    ${TI_CHECKBOX_1}
    Checkbox Should Not Be Selected    ${TI_CHECKBOX_2}

The Internet — Dynamic Loading Async Element (POM)
    [Documentation]
    ...    test_id: TC-04
    ...    short_name: The Internet Dynamic Load
    ...    site: The Internet
    ...    base_url: https://the-internet.herokuapp.com
    ...    url: https://the-internet.herokuapp.com/dynamic_loading/2
    ...    category: DYNAMIC UI
    ...    checks: Clicks Start on /dynamic_loading/2 via POM resource and waits for the asynchronously rendered 'Hello World!' heading to become visible.
    ...    why: Demonstrates explicit wait synchronization for asynchronous UI rendering without hardcoded sleeps.
    [Tags]    TC-04    TheInternet    dynamic-ui    pom
    Open Internet Page In Headless Chrome    /dynamic_loading/2
    Wait Until Element Is Visible    css:h3
    Element Should Contain    css:h3    Dynamically Loaded Page Elements
    Click Button    ${TI_DYN_START_BTN}
    Wait Until Element Is Visible    ${TI_DYN_FINISH_H4}    timeout=20s
    Element Text Should Be    ${TI_DYN_FINISH_H4}    Hello World!

The Internet — Invalid Form Authentication Rejection
    [Documentation]
    ...    test_id: TC-06
    ...    short_name: The Internet Invalid Login
    ...    site: The Internet
    ...    base_url: https://the-internet.herokuapp.com
    ...    url: https://the-internet.herokuapp.com/login
    ...    category: NEGATIVE
    ...    checks: Submits invalid username and password credentials on /login via POM resource and confirms the user remains on the login page while displaying the expected error flash banner.
    ...    why: Confirms server-side credential rejection and clear error feedback against unauthorized login attempts.
    [Tags]    TC-06    TheInternet    negative    pom
    Open Internet Page In Headless Chrome    /login
    Wait Until Element Is Visible    css:h2
    Element Text Should Be    css:h2    Login Page
    Submit Form Authentication    invalid_user    wrong_password
    Wait Until Element Is Visible    ${TI_FLASH_BANNER}
    Location Should Be    ${INTERNET_URL}/login
    Element Should Contain    ${TI_FLASH_BANNER}    Your username is invalid!
