from flask import jsonify
from sqlalchemy.exc import IntegrityError
from api.exceptions import TraineeError, TraineeValidationError, TraineeNotFoundError, TraineeConflictError, TraineeUnprocessableError

def response(message, code):
    return jsonify({"status":"error","data":None,"message":message}), code

def register_error_handlers(app):
    @app.errorhandler(TraineeValidationError)
    def validation(e): return response(e.message, 400)
    @app.errorhandler(TraineeNotFoundError)
    def not_found(e): return response(e.message, 404)
    @app.errorhandler(TraineeConflictError)
    def conflict(e): return response(e.message, 409)
    @app.errorhandler(TraineeUnprocessableError)
    def unprocessable(e): return response(e.message, 422)
    @app.errorhandler(TraineeError)
    def base_error(e): return response(e.message, e.status_code)
    @app.errorhandler(IntegrityError)
    def integrity(e): return response("A record with that unique value already exists.", 409)
    @app.errorhandler(404)
    def page_not_found(e): return response("Route not found.", 404)
    @app.errorhandler(500)
    def server_error(e): return response("Internal server error.", 500)
