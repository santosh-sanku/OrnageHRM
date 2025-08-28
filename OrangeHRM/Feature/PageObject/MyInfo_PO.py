

class MYINFOPageObject:

    # my_info_xpath = "//a//span[text()='My Info']"
    my_info_xpath = "//span[normalize-space()='My Info']"

    ### Personal Details
    employee_first_name_xpath = "//input[@placeholder='First Name']"
    employee_middle_name_xpath = "//input[@placeholder='Middle Name']"
    employee_last_name_xpath = "//input[@placeholder='Last Name']"
    employee_id_xpath = "(//input)[5]"
    employee_other_id_xpath = "(//input)[6]"
    driver_license_number_xpath = "(//input)[7]"

    license_expiry_calender_xpath = "(//input[@placeholder='yyyy-dd-mm'])[1]"
    license_expiry_year_dd_xpath = "//li[@class='oxd-calendar-selector-year']//i"
    license_expiry_year_value_xpath = "//li[@class='oxd-calendar-dropdown--option'][text()='{value}']"
    # license_expiry_year_value_xpath = "//li[@class='oxd-calendar-dropdown--option'][text()='2024']"
    license_expiry_month_dd_xpath = "//li[@class='oxd-calendar-selector-month']//i"
    license_expiry_month_value_xpath = "//li[@class='oxd-calendar-dropdown--option'][text()='{value}']"
    # license_expiry_month_value_xpath = "//li[@class='oxd-calendar-dropdown--option'][text()='September']"
    license_expiry_date_value_xpath = "//div[@class='oxd-calendar-date'][text()='{value}']"
    # license_expiry_date_value_xpath = "//div[@class='oxd-calendar-date'][text()='25']"

    nationality_dd_xpath = "(//div[@class='oxd-select-text-input'])[1]"
    # nationality_dd_xpath = "(//i[@class='oxd-icon bi-caret-down-fill oxd-select-text--arrow'])[1]"
    nationality_value_xpath = "//div[@class='oxd-select-option']//span[text()='Indian']"

    nationality_option_value_xpath = "//div[@class='oxd-select-option']//span[text()='{value}']"

    marital_status_dd_xpath = "(//div[@class='oxd-select-text-input'])[2]"
    # marital_status_dd_xpath = "(//i[@class='oxd-icon bi-caret-down-fill oxd-select-text--arrow'])[2]"
    marital_status_value_single_xpath = "//div[@class='oxd-select-option']//span[text()='Single']"
    marital_status_value_married_xpath = "//div[@class='oxd-select-option']//span[text()='Married']"
    marital_status_value_other_xpath = "//div[@class='oxd-select-option']//span[text()='Other']"
    ###
    marital_status_value_option_xpath = "//div[@class='oxd-select-option']//span[text()='{value}']"

    male_xpath = "(//input[@type='radio'])[1]"
    female_xpath = "(//input[@type='radio'])[2]"
    # male_xpath = "//input[@type='radio' and @value='1']"
    # female_xpath = "//input[@type='radio' and @value='2']"
    ###
    gender_value_option_xpath = "//input[@type='radio' and @value='{value}']"

    save_button_personal_xpath = "(//button[@type='submit'])[1]"

    personal_details_toast_message = "//div[@class='oxd-toast-container oxd-toast-container--bottom']"

    # Custom Fields
    blood_type_dd_xpath = "(//div[@class='oxd-select-text-input'])[3]"
    blood_type_value_xpath = "//div[@class='oxd-select-option']//span[text()='{value}']"
    test_field_xpath = "(//input[@class='oxd-input oxd-input--active'])[7]"
    save_button_custom_filed_xpath = "(//button[@type='submit'])[2]"

    # Add Attachment
    add_attach_button_xpath = "//button//i[@class='oxd-icon bi-plus oxd-button-icon']"
    browse_icon_xpath = "//div[@class='oxd-file-div oxd-file-div--active']//i"
    comment_xpath = "//textarea[@placeholder='Type comment here']"
    save_button_add_attach_xpath = "(//button[@type='submit'])[3]"


    ### Contact details
    contact_details_xpath = "//a[text()='Contact Details']"
    # Address
    street_1_xpath = "(//input[@class='oxd-input oxd-input--active'])[2]"
    street_2_xpath = "(//input[@class='oxd-input oxd-input--active'])[3]"
    city_xpath = "(//input[@class='oxd-input oxd-input--active'])[4]"
    state_xpath = "(//input[@class='oxd-input oxd-input--active'])[5]"
    zip_xpath = "(//input[@class='oxd-input oxd-input--active'])[6]"
    country_dd_xpath = "//div[@class='oxd-select-text oxd-select-text--active']"
    country_value_xpath = "//div[@role='option']//span[text()='India']"

    # Telephone
    home_xpath = "(//input[@class='oxd-input oxd-input--active'])[7]"
    mobile_xpath = "(//input[@class='oxd-input oxd-input--active'])[8]"
    work_xpath = "(//input[@class='oxd-input oxd-input--active'])[9]"

    # Email
    work_email_xpath = "(//input[@class='oxd-input oxd-input--active'])[10]"
    other_email_xpath = "(//input[@class='oxd-input oxd-input--active'])[11]"

    save_button_xpath = "(//button[text()=' Save '])[1]"

    # Attachments
    add_button_xpath = "//i[@class='oxd-icon bi-plus oxd-button-icon']"
    browse_button_xpath = "//div[@class='oxd-file-button'][text()='Browse']"
    comment_xpath = "//textarea[@placeholder='Type comment here']"
    cancel_attchment_button_xpath = "//button[text()=' Cancel ']"
    save_attachment_button_xpath = "(//button[text()=' Save '])[2]"