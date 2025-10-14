from fastapi import APIRouter

router = APIRouter(prefix="/status", tags=["Status"])

@router.get("/health")
def health():
    return {"ok": True}
