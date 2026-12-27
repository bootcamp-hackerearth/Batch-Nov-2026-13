class TraineeError(Exception):
    status_code = 400
    def __init__(self, message="Trainee request failed"):
        super().__init__(message)
        self.message = message
class TraineeValidationError(TraineeError): status_code = 400
class TraineeNotFoundError(TraineeError): status_code = 404
class TraineeConflictError(TraineeError): status_code = 409
class TraineeUnprocessableError(TraineeError): status_code = 422
