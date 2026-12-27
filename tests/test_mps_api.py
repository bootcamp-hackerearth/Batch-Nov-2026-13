
import io

import pytest

from app import db
from app.models import Item, MPSLine


@pytest.fixture
def mps_item(app):
    with app.app_context():
        db.session.add(Item(item_id="MPS-ITEM"))
        db.session.commit()

        yield

        db.session.rollback()


def test_mps_csv_import_success(client, mps_item):
    csv_content = (
        "item_id,week_start,quantity,source\n"
        "MPS-ITEM,2026-12-14,100,forecast\n"
        "MPS-ITEM,2026-12-21,150,sales_order\n"
    )

    response = client.post(
        "/api/v1/mps/import",
        data={
            "file": (
                io.BytesIO(csv_content.encode("utf-8")),
                "mps.csv"
            )
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 200
    assert response.json["rows_loaded"] == 2
    assert response.json["rows_rejected"] == 0


def test_mps_csv_import_invalid_header(client):
    csv_content = (
        "product,date,amount\n"
        "MPS-ITEM,2026-12-14,100\n"
    )

    response = client.post(
        "/api/v1/mps/import",
        data={
            "file": (
                io.BytesIO(csv_content.encode("utf-8")),
                "invalid.csv"
            )
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 400
    assert response.json["error"] == "Bad CSV header"


def test_mps_csv_import_rejects_invalid_rows(client, mps_item):
    csv_content = (
        "item_id,week_start,quantity,source\n"
        "MPS-ITEM,2026-12-14,100,forecast\n"
        "UNKNOWN,2026-12-21,150,forecast\n"
        "MPS-ITEM,invalid-date,200,forecast\n"
    )

    response = client.post(
        "/api/v1/mps/import",
        data={
            "file": (
                io.BytesIO(csv_content.encode("utf-8")),
                "mps.csv"
            )
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 200
    assert response.json["rows_loaded"] == 1
    assert response.json["rows_rejected"] == 2


def test_mps_csv_file_required(client):
    response = client.post("/api/v1/mps/import")

    assert response.status_code == 400
