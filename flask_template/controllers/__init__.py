from . import admin, design_lab, dogs, home, language


def register_controllers(app):
    """Register every controller (blueprint) here. One line per controller."""
    app.register_blueprint(home.bp)
    app.register_blueprint(dogs.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(language.bp)
    app.register_blueprint(design_lab.bp)
