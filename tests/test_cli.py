from app.extensions import db
from app.models import Item


def test_cli_init_and_idempotent_seed(app):
    runner = app.test_cli_runner()

    db.drop_all()

    result = runner.invoke(args=["init-db"])
    assert result.exit_code == 0, result.output
    assert "Initialized the database." in result.output

    result = runner.invoke(args=["seed-db"])
    assert result.exit_code == 0, result.output
    assert "Seeded 5 item(s)." in result.output

    result = runner.invoke(args=["seed-db"])
    assert result.exit_code == 0, result.output
    assert "Seeded 0 item(s)." in result.output

    items = db.session.execute(
        db.select(Item).order_by(Item.id)
    ).scalars().all()

    assert len(items) == 5
    assert sum(item.quantity for item in items) == 157
