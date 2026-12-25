from PyQt5.QtWidgets import QMessageBox
from input_tab import InputTab
import database

def test_save_writes_record(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *args, **kwargs: None)
    tab = InputTab()
    tab.dependents.setValue(2)
    tab.union_member.setCurrentText('Да')
    tab.year.setText('2026')
    tab.ndfl_slider.setValue(13)
    tab.save()
    rows = database.session.query(database.Record).all()
    assert len(rows) == 1
    assert rows[0].dependents == 2
    assert rows[0].year == 2026
    assert rows[0].union_member is True
    assert rows[0].ndfl == 3263.0
    assert rows[0].union_fee == 280.0
    assert rows[0].total_withheld == 3543.0
