from input_tab import InputTab

def test_total_calculation_shows_result():
    tab = InputTab()
    tab.dependents.setValue(2)
    tab.union_member.setCurrentText('Да')
    tab.ndfl_slider.setValue(13)
    tab.calculate_total()
    assert tab.total_result.text() == '3543.00'
