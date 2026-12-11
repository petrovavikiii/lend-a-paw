def test_seed_db_runs(app):
    result = app.test_cli_runner().invoke(args=["seed-db"])
    assert result.exit_code == 0
    assert "Added sample data" in result.output
