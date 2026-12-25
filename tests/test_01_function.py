from input_tab import InputTab

def test_ndfl_formula():
    tab = InputTab()
    tab.dependents.setValue(2)
    tab.ndfl_slider.setValue(13)
    assert tab._calculate_ndfl() == 3263.0
