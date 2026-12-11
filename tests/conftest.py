import os
import shutil
import tempfile

import pytest

from flask_template import create_app
from flask_template.db import init_db


@pytest.fixture
def app():
    db_fd, db_path = tempfile.mkstemp()
    uploads_path = tempfile.mkdtemp()
    app = create_app(
        {
            "TESTING": True,
            "DATABASE": db_path,
            "UPLOAD_FOLDER": uploads_path,
        }
    )

    with app.app_context():
        init_db()

    yield app

    os.close(db_fd)
    os.unlink(db_path)
    shutil.rmtree(uploads_path, ignore_errors=True)


@pytest.fixture
def client(app):
    return app.test_client()
