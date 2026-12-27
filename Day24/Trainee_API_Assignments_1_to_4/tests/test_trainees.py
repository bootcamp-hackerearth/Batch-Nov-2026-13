def data(name="Test Trainee",score=75): return {"name":name,"score":score}

def test_full_lifecycle_create_get_update_delete_confirm_404(client):
    r=client.post("/api/v1/trainees",json=data()); assert r.status_code==201
    body=r.get_json(); assert body["data"]["name"]=="Test Trainee"; tid=body["data"]["id"]
    r=client.get(f"/api/v1/trainees/{tid}"); assert r.status_code==200; assert r.get_json()["data"]["score"]==75
    r=client.patch(f"/api/v1/trainees/{tid}",json={"score":88}); assert r.status_code==200; assert r.get_json()["data"]["score"]==88
    r=client.delete(f"/api/v1/trainees/{tid}"); assert r.status_code==204
    r=client.get(f"/api/v1/trainees/{tid}"); assert r.status_code==404; assert r.get_json()["status"]=="error"

def test_list_filter_pagination_200(client):
    client.post("/api/v1/trainees",json=data("Pass",80)); client.post("/api/v1/trainees",json=data("Fail",20))
    r=client.get("/api/v1/trainees?status=passing&page=1&per_page=1")
    assert r.status_code==200 and r.get_json()["total"]==1 and r.get_json()["data"][0]["name"]=="Pass"

def test_validation_400(client):
    r=client.post("/api/v1/trainees",json={"name":"","score":50})
    assert r.status_code==400 and r.get_json()["status"]=="error"

def test_duplicate_conflict_409(client):
    client.post("/api/v1/trainees",json=data("Same",55))
    r=client.post("/api/v1/trainees",json=data("Same",65))
    assert r.status_code==409 and r.get_json()["status"]=="error"

def test_out_of_range_422(client):
    r=client.post("/api/v1/trainees",json=data("Too High",101))
    assert r.status_code==422 and r.get_json()["status"]=="error"

def test_unknown_route_json_404(client):
    r=client.get("/api/v1/no-such-route")
    assert r.status_code==404 and r.is_json

def test_deliberate_500_json(client):
    r=client.get("/api/v1/debug/raise-500")
    assert r.status_code==500 and r.is_json

def test_put_replace_and_missing(client):
    r=client.post("/api/v1/trainees",json=data("Old",60)); tid=r.get_json()["data"]["id"]
    r=client.put(f"/api/v1/trainees/{tid}",json=data("New",90))
    assert r.status_code==200 and r.get_json()["data"]["name"]=="New"
    assert client.put("/api/v1/trainees/99999",json=data("Missing",40)).status_code==404

def test_batch_relationship(client,app):
    from app import db
    from api.models import Batch,Trainee
    with app.app_context():
        b=Batch(name="Batch A"); b.trainees.append(Trainee(name="Batch Member",score=70))
        db.session.add(b); db.session.commit(); bid=b.id
    r=client.get(f"/api/v1/batches/{bid}/trainees")
    assert r.status_code==200 and r.get_json()["data"][0]["name"]=="Batch Member"

# Status-code coverage map:
# 200 -> test_list_filter_pagination_200, test_put_replace_and_missing
# 201 -> test_full_lifecycle_create_get_update_delete_confirm_404
# 204 -> test_full_lifecycle_create_get_update_delete_confirm_404
# 400 -> test_validation_400
# 404 -> test_unknown_route_json_404, lifecycle test, test_put_replace_and_missing
# 409 -> test_duplicate_conflict_409
# 422 -> test_out_of_range_422
# 500 -> test_deliberate_500_json
# Additional important coverage gap addressed: test_batch_relationship.
