*** Settings ***
Documentation       Robot Framework UI Tests for DemoQA using POM Resource (https://demoqa.com)
Resource            ../../resources/demoqa_page.resource
Test Teardown       Close All Browsers

*** Test Cases ***
DemoQA — Practice Form Validation & Submission Modal (POM)
    [Documentation]
    ...    test_id: TC-09
    ...    short_name: DemoQA Practice Form
    ...    site: DemoQA
    ...    base_url: https://demoqa.com
    ...    url: https://demoqa.com/automation-practice-form
    ...    category: FORMS
    ...    checks: Submits an empty Practice Form to confirm required-field validation, then fills student details, submits, and verifies the confirmation modal summary table.
    ...    why: Validates both negative client-side required-field constraints and accurate end-to-end form submission rendering across inputs, radios, checkboxes, and modals.
    [Tags]    TC-09    DemoQA    forms    pom
    Open DemoQA Page In Headless Chrome    ${DQ_FORM_PATH}
    Wait Until Element Is Visible    ${DQ_FIRST_NAME}
    Dismiss DemoQA Overlays
    Element Text Should Be    css:h1    Practice Form
    Verify Empty Practice Form Validation
    Fill And Submit Practice Form    Test    Student    1234567890    123 QA Automation Ave
    Wait Until Element Is Visible    ${DQ_MODAL_CONTENT}
    Element Text Should Be    ${DQ_MODAL_TITLE}    Thanks for submitting the form
    Element Should Contain    ${DQ_MODAL_BODY}    Test Student
    Element Should Contain    ${DQ_MODAL_BODY}    Male
    Element Should Contain    ${DQ_MODAL_BODY}    1234567890
    Element Should Contain    ${DQ_MODAL_BODY}    Sports
    Element Should Contain    ${DQ_MODAL_BODY}    123 QA Automation Ave

DemoQA — Web Tables Add, Search & Delete Record (POM)
    [Documentation]
    ...    test_id: TC-10
    ...    short_name: DemoQA Web Tables CRUD
    ...    site: DemoQA
    ...    base_url: https://demoqa.com
    ...    url: https://demoqa.com/webtables
    ...    category: TABLES
    ...    checks: Adds a synthetic record via the DemoQA Web Tables modal, searches by department to verify the created row, deletes the record, and confirms original row count restoration.
    ...    why: Verifies dynamic CRUD table operations, modal form persistence, real-time search filtering, and row deletion state consistency.
    [Tags]    TC-10    DemoQA    tables    pom
    Open DemoQA Page In Headless Chrome    ${DQ_TABLES_PATH}
    Wait Until Element Is Visible    ${DQ_ADD_BTN}
    Dismiss DemoQA Overlays
    ${initial_count}=    Get Element Count    ${DQ_TABLE_ROWS}
    Should Be True    ${initial_count} >= 1
    Add Web Table Record    Sample    Record    row01@qa.test    29    95000    QA Engineering
    ${expected_after_add}=    Evaluate    ${initial_count} + 1
    ${after_add_count}=    Get Element Count    ${DQ_TABLE_ROWS}
    Should Be Equal As Integers    ${after_add_count}    ${expected_after_add}
    Input Text    ${DQ_SEARCH_BOX}    QA Engineering
    ${matched_count}=    Get Element Count    ${DQ_TABLE_ROWS}
    Should Be Equal As Integers    ${matched_count}    1
    Element Should Contain    ${DQ_TABLE_ROWS}    Sample
    Element Should Contain    ${DQ_TABLE_ROWS}    QA Engineering
    Scroll And Click Element    ${DQ_WT_FIRST_DELETE}
    ${after_delete_filtered}=    Get Element Count    ${DQ_TABLE_ROWS}
    Should Be Equal As Integers    ${after_delete_filtered}    0
    Clear Search Box
    ${final_count}=    Get Element Count    ${DQ_TABLE_ROWS}
    Should Be Equal As Integers    ${final_count}    ${initial_count}
