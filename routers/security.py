from typing import Annotated, Optional
from fastapi import APIRouter, Depends, Header, HTTPException, Query, status

VALID_TOKEN = "secret-token"  # Part 7: token value

def verify_token(
    token_query: Optional[str] = Query(None, alias="token", description="Token via query"),
    token_header: Optional[str] = Header(None, alias="X-Token", description="Token via header"),
) -> str:
    token = token_query or token_header
    if token != VALID_TOKEN:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
    return token

TokenDep = Annotated[str, Depends(verify_token)]  # Part 7: Annotated dependency

# Part 7: router-level protected endpoints
secure_router = APIRouter(prefix="/secure", tags=["Security"], dependencies=[Depends(verify_token)])

@secure_router.get("/ping", summary="Router-level protected ping")
def secure_ping():
    return {"message": "Secure router ping ok"}

# Part 7: route-level protected endpoint
router = APIRouter(prefix="", tags=["Security"])

@router.get("/secure-data", summary="Route-level protected data")
def secure_data(token: TokenDep):
    return {"message": "Secure data access granted"}
