from flask import Blueprint, request
from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from app import db
from api.models import Trainee
from api.exceptions import TraineeValidationError, TraineeNotFoundError, TraineeConflictError, TraineeUnprocessableError

trainees_bp = Blueprint("trainees", __name__)
def success(data=None, message=None, code=200, **meta):
    body={"status":"success","data":data,"message":message}; body.update(meta); return body,code
def validate(data, partial=False):
    if not isinstance(data,dict): raise TraineeValidationError("Request body must be a JSON object.")
    if not partial and ("name" not in data or "score" not in data): raise TraineeValidationError("Both name and score are required.")
    if "name" in data:
        if not isinstance(data["name"],str) or not data["name"].strip(): raise TraineeValidationError("Name must be a non-empty string.")
        if len(data["name"].strip())>50: raise TraineeValidationError("Name must be 50 characters or fewer.")
    if "score" in data:
        s=data["score"]
        if isinstance(s,bool) or not isinstance(s,int): raise TraineeValidationError("Score must be an integer.")
        if s<0 or s>100: raise TraineeUnprocessableError("Score must be between 0 and 100.")
    return data
def get_one(tid):
    obj=db.session.get(Trainee,tid)
    if obj is None: raise TraineeNotFoundError(f"Trainee {tid} not found.")
    return obj

@trainees_bp.get("")
def list_all():
    stmt=select(Trainee)
    status=request.args.get("status")
    if status:
        if status not in ("passing","failing"): raise TraineeValidationError("status must be 'passing' or 'failing'.")
        stmt=stmt.where(Trainee.score>=50 if status=="passing" else Trainee.score<50)
    try: page=int(request.args.get("page",1)); per=int(request.args.get("per_page",10))
    except ValueError: raise TraineeValidationError("page and per_page must be integers.")
    if page<1 or per<1 or per>100: raise TraineeValidationError("page must be >= 1 and per_page must be 1-100.")
    total=db.session.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
    rows=db.session.execute(stmt.order_by(Trainee.id).limit(per).offset((page-1)*per)).scalars().all()
    return success([x.to_dict() for x in rows],"Trainees retrieved.",page=page,per_page=per,total=total)

@trainees_bp.get("/<int:tid>")
def get_by_id(tid): return success(get_one(tid).to_dict(),"Trainee retrieved.")

@trainees_bp.post("")
def create():
    d=validate(request.get_json(silent=True)); obj=Trainee(name=d["name"].strip(),score=d["score"])
    db.session.add(obj)
    try: db.session.commit()
    except IntegrityError:
        db.session.rollback(); raise TraineeConflictError("A trainee with that name already exists.")
    return success(obj.to_dict(),"Trainee created.",201)

@trainees_bp.put("/<int:tid>")
def replace(tid):
    obj=get_one(tid); d=validate(request.get_json(silent=True))
    obj.name=d["name"].strip(); obj.score=d["score"]
    try: db.session.commit()
    except IntegrityError:
        db.session.rollback(); raise TraineeConflictError("A trainee with that name already exists.")
    return success(obj.to_dict(),"Trainee replaced.")

@trainees_bp.patch("/<int:tid>")
def update(tid):
    obj=get_one(tid); d=validate(request.get_json(silent=True),True)
    if not d: raise TraineeValidationError("At least one field is required.")
    if "name" in d: obj.name=d["name"].strip()
    if "score" in d: obj.score=d["score"]
    try: db.session.commit()
    except IntegrityError:
        db.session.rollback(); raise TraineeConflictError("A trainee with that name already exists.")
    return success(obj.to_dict(),"Trainee updated.")

@trainees_bp.delete("/<int:tid>")
def delete(tid):
    obj=get_one(tid); db.session.delete(obj); db.session.commit(); return "",204
