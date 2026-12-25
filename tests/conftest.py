import os
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import pytest
from PyQt5.QtWidgets import QApplication

@pytest.fixture(scope='session', autouse=True)
def qapp():
    return QApplication.instance() or QApplication([])

@pytest.fixture(autouse=True)
def clean_db(monkeypatch):
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    import database, input_tab, chart_tab
    engine = create_engine('sqlite:///:memory:')
    database.Base.metadata.create_all(engine)
    test_session = sessionmaker(bind=engine)()
    for module in (database, input_tab, chart_tab):
        monkeypatch.setattr(module, 'session', test_session)
    yield test_session
    test_session.close()

