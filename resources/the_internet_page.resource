*** Settings ***
Documentation       Robot Framework Page Object Resource for The Internet (https://the-internet.herokuapp.com)
Library             SeleniumLibrary

*** Variables ***
${INTERNET_URL}         https://the-internet.herokuapp.com
${TI_CHECKBOX_1}        xpath:(//form[@id='checkboxes']/input[@type='checkbox'])[1]
${TI_CHECKBOX_2}        xpath:(//form[@id='checkboxes']/input[@type='checkbox'])[2]
${TI_DYN_START_BTN}     css:#start button
${TI_DYN_FINISH_H4}     css:#finish h4
${TI_LOGIN_USER}        id:username
${TI_LOGIN_PASS}        id:password
${TI_LOGIN_SUBMIT}      css:button[type='submit']
${TI_FLASH_BANNER}      id:flash

*** Keywords ***
Open Internet Page In Headless Chrome
    [Arguments]    ${path}    ${timeout}=20s
    ${options}=    Evaluate    sys.modules['selenium.webdriver'].ChromeOptions()    sys
    Call Method    ${options}    add_argument    --headless\=new
    Call Method    ${options}    add_argument    --window-size\=1440,900
    Call Method    ${options}    add_argument    --disable-gpu
    Call Method    ${options}    add_argument    --no-sandbox
    Open Browser    ${INTERNET_URL}${path}    chrome    options=${options}
    Set Selenium Timeout    ${timeout}

Submit Form Authentication
    [Arguments]    ${username}    ${password}
    Wait Until Element Is Visible    ${TI_LOGIN_USER}
    Input Text    ${TI_LOGIN_USER}    ${username}
    Input Text    ${TI_LOGIN_PASS}    ${password}
    Click Button    ${TI_LOGIN_SUBMIT}
