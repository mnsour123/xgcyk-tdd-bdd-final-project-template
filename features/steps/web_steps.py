@when('I set the "{element_name}" to "{text_string}"')
def step_impl(context, element_name, text_string):
    element_id = ID_PREFIX + element_name.lower().replace(" ", "_")
    element = UI.locate(By.ID, element_id)
    element.clear()
    element.send_keys(text_string)

@when('I select "{text}" in the "{element_name}" dropdown')
def step_impl(context, text, element_name):
    element_id = ID_PREFIX + element_name.lower().replace(" ", "_")
    element = Select(UI.locate(By.ID, element_id))
    element.select_by_visible_text(text)

@then('I should see "{text}" in the results')
def step_impl(context, text):
    found = WebDriverWait(context.driver, context.wait_seconds).until(
        expected_conditions.text_to_be_present_in_element(
            (By.ID, 'search_results'), text
        )
    )
    assert found

@then('I should not see "{text}" in the results')
def step_impl(context, text):
    element = context.driver.find_element(By.ID, 'search_results')
    assert text not in element.text

@then('I should see the message "{message}"')
def step_impl(context, message):
    found = WebDriverWait(context.driver, context.wait_seconds).until(
        expected_conditions.text_to_be_present_in_element(
            (By.ID, 'flash_message'), message
        )
    )
    assert found
