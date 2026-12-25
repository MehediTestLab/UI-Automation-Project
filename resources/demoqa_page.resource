*** Settings ***
Documentation       Robot Framework Page Object Resource for DemoQA (https://demoqa.com)
Library             SeleniumLibrary

*** Variables ***
${DEMOQA_URL}               https://demoqa.com
${DQ_FORM_PATH}             /automation-practice-form
${DQ_TABLES_PATH}           /webtables

# Practice Form locators
${DQ_FORM}                  id:userForm
${DQ_FIRST_NAME}            id:firstName
${DQ_LAST_NAME}             id:lastName
${DQ_EMAIL}                 id:userEmail
${DQ_GENDER_MALE}           css:label[for='gender-radio-1']
${DQ_MOBILE}                id:userNumber
${DQ_HOBBY_SPORTS}          css:label[for='hobbies-checkbox-1']
${DQ_ADDRESS}               id:currentAddress
${DQ_SUBMIT_BTN}            id:submit
${DQ_MODAL_CONTENT}         css:.modal-content
${DQ_MODAL_TITLE}           id:example-modal-sizes-title-lg
${DQ_MODAL_BODY}            css:.modal-body table tbody

# Web Tables locators
${DQ_ADD_BTN}               id:addNewRecordButton
${DQ_SEARCH_BOX}            id:searchBox
${DQ_TABLE_ROWS}            css:table tbody tr
${DQ_WT_MODAL_TITLE}        id:registration-form-modal
${DQ_WT_AGE}                id:age
${DQ_WT_SALARY}             id:salary
${DQ_WT_DEPARTMENT}         id:department
${DQ_WT_FIRST_DELETE}       css:table tbody tr [title='Delete']

*** Keywords ***
Open DemoQA Page In Headless Chrome
    [Arguments]    ${path}    ${timeout}=20s
    ${options}=    Evaluate    sys.modules['selenium.webdriver'].ChromeOptions()    sys
    Call Method    ${options}    add_argument    --headless\=new
    Call Method    ${options}    add_argument    --window-size\=1440,900
    Call Method    ${options}    add_argument    --disable-gpu
    Call Method    ${options}    add_argument    --no-sandbox
    Call Method    ${options}    add_argument    --disable-dev-shm-usage
    Open Browser    ${DEMOQA_URL}${path}    chrome    options=${options}
    Set Selenium Timeout    ${timeout}

Dismiss DemoQA Overlays
    Execute Javascript    document.querySelectorAll('#fixedban, footer, iframe[id^="google_ads"]').forEach(el => el.remove());

Scroll And Click Element
    [Arguments]    ${locator}
    Wait Until Element Is Visible    ${locator}
    ${elem}=    Get WebElement    ${locator}
    Execute Javascript    arguments[0].scrollIntoView({block: 'center'});    ARGUMENTS    ${elem}
    Click Element    ${locator}

Verify Empty Practice Form Validation
    Scroll And Click Element    ${DQ_SUBMIT_BTN}
    ${classes}=    Get Element Attribute    ${DQ_FORM}    class
    Should Contain    ${classes}    was-validated
    ${first_name_el}=    Get WebElement    ${DQ_FIRST_NAME}
    ${is_valid}=    Execute Javascript    return arguments[0].checkValidity();    ARGUMENTS    ${first_name_el}
    Should Be Equal    ${is_valid}    ${False}
    Page Should Not Contain Element    ${DQ_MODAL_CONTENT}

Fill And Submit Practice Form
    [Arguments]    ${first_name}    ${last_name}    ${mobile}    ${address}
    Input Text    ${DQ_FIRST_NAME}    ${first_name}
    Input Text    ${DQ_LAST_NAME}    ${last_name}
    Scroll And Click Element    ${DQ_GENDER_MALE}
    Input Text    ${DQ_MOBILE}    ${mobile}
    Scroll And Click Element    ${DQ_HOBBY_SPORTS}
    Input Text    ${DQ_ADDRESS}    ${address}
    Scroll And Click Element    ${DQ_SUBMIT_BTN}

Add Web Table Record
    [Arguments]    ${first_name}    ${last_name}    ${email}    ${age}    ${salary}    ${department}
    Click Button    ${DQ_ADD_BTN}
    Wait Until Element Is Visible    ${DQ_WT_MODAL_TITLE}
    Input Text    ${DQ_FIRST_NAME}    ${first_name}
    Input Text    ${DQ_LAST_NAME}    ${last_name}
    Input Text    ${DQ_EMAIL}    ${email}
    Input Text    ${DQ_WT_AGE}    ${age}
    Input Text    ${DQ_WT_SALARY}    ${salary}
    Input Text    ${DQ_WT_DEPARTMENT}    ${department}
    Click Button    ${DQ_SUBMIT_BTN}
    Wait Until Element Is Not Visible    ${DQ_WT_MODAL_TITLE}

Clear Search Box
    Click Element    ${DQ_SEARCH_BOX}
    Press Keys    ${DQ_SEARCH_BOX}    CTRL+a+BACKSPACE
