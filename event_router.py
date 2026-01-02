from fastapi import APIRouter, HTTPException
from service import event_service

router = APIRouter()

# GET: Ambil semua event
@router.get("/events")
def get_events():
    return event_service.get_all_events()

# GET: Ambil detail 1 event
@router.get("/events/{id}")
def get_event(id: int):
    event = event_service.get_event_by_id(id)
    if not event:
        raise HTTPException(status_code=404, detail="Event tidak ditemukan")
    return event

# POST: Tambah event baru
@router.post("/events")
def post_event(event: dict):
    try:
        return event_service.create_new_event(event)
    except Exception as e:
        # Jika validasi di service gagal (raise Exception), kirim error 400
        raise HTTPException(status_code=400, detail=str(e))

# DELETE: Hapus event
@router.delete("/events/{id}")
def delete_event(id: int):
    success = event_service.delete_event_by_id(id)
    if not success:
        raise HTTPException(status_code=404, detail="Event tidak ditemukan")
    return {"message": "Deleted"}