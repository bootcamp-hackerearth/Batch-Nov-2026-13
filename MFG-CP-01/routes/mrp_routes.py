from models.mrp_run import MRPRun
from models.exception import MRPException


@mrp_bp.route(
    "/api/v1/mrp/runs/<int:run_id>/exceptions",
    methods=["GET"]
)
def get_mrp_exceptions(run_id):

    mrp_run = MRPRun.query.get(run_id)

    if mrp_run is None:
        return {
            "success": False,
            "message": "MRP run not found"
        }, 404

    exceptions = MRPException.query.filter_by(
        run_id=run_id
    ).all()

    result = []

    for exception in exceptions:
        result.append({
            "id": exception.id,
            "run_id": exception.run_id,
            "item_id": exception.item_id,
            "exception_type": exception.exception_type,
            "message": exception.message,
            "shortage_quantity": (
                float(exception.shortage_quantity)
                if exception.shortage_quantity is not None
                else None
            ),
            "affected_date": (
                exception.affected_date.isoformat()
                if exception.affected_date
                else None
            ),
            "status": exception.status
        })

    return {
        "success": True,
        "run_id": run_id,
        "total_exceptions": len(result),
        "exceptions": result
    }, 200
