from input_tab import InputTab

def test_ndfl_button_event():
    tab = InputTab()
    tab.dependents.setValue(2)
    tab.ndfl_button.click()
    assert tab.ndfl_result.text() == '3263.00'
