

class AdminPageObject:

    admin_menu_xpath = "//span[normalize-space()='Admin']"

    reset_button_xpath = "//button[normalize-space()='Reset']"
    submit_button_xpath = "//button[@type='submit']"

    username_textfield_xpath = "//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@class='oxd-input oxd-input--active']"
    employee_name_textfield_xpath = "//input[@placeholder='Type for hints...']"

    # table_tr_xpath = "//div[contains(@class,'orangehrm-container')]//div[contains(@class,'oxd-table-body')]//div[contains(@class,'oxd-table-card')]//div[contains(@class,'oxd-table-row oxd-table-row--with-border')]"
    table_tr_xpath = "//div[@class='oxd-table-row oxd-table-row--with-border']"
