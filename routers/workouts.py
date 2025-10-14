from fastapi import APIRouter, HTTPException, status, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from schemas.workouts import WorkoutCreate, WorkoutUpdate, WorkoutOut

# Part 4: domain router
router = APIRouter(prefix="/workouts", tags=["Workouts"])

 # Part 3/5: in-memory storage
WORKOUTS: dict[int, WorkoutOut] = {}
NEXT_ID = 1

# Part 6: templates
templates = Jinja2Templates(directory="templates")

# Part 3: POST create
@router.post(
    "",
    response_model=WorkoutOut,
    status_code=status.HTTP_201_CREATED,
    summary="Create a workout",
    description="Accepts WorkoutCreate, assigns id, returns WorkoutOut."
)
def create_workout(payload: WorkoutCreate) -> WorkoutOut:
    global NEXT_ID
    item = WorkoutOut(
        id=NEXT_ID,
        title=payload.title,
        duration_min=payload.duration_min,
        description=payload.description,
    )
    WORKOUTS[NEXT_ID] = item
    NEXT_ID += 1
    return item

# Part 3: PUT update
@router.put(
    "/{id}",
    response_model=WorkoutOut,
    summary="Update a workout",
    description="Updates only provided fields and preserves others."
)
def update_workout(id: int, payload: WorkoutUpdate) -> WorkoutOut:
    current = WORKOUTS.get(id)
    if current is None:
        raise HTTPException(status_code=404, detail="Workout not found")

    data = current.model_dump()
    patch = payload.model_dump(exclude_unset=True)
    data.update(patch)

    updated = WorkoutOut(**data)
    WORKOUTS[id] = updated
    return updated


# Part 5: GET list non-archived
@router.get(
    "",
    response_model=list[WorkoutOut],
    summary="List active workouts",
    description="Returns all non-archived workouts."
)
def list_workouts() -> list[WorkoutOut]:
    return [w for w in WORKOUTS.values() if not w.archived]


# Part 5: GET by id with error handling
@router.get(
    "/{id}",
    response_model=WorkoutOut,
    summary="Get workout by id",
    description=(
        "Validates id. Returns 400 for negative id, 404 if not found, "
        "410 if archived."
    ),
)
def get_workout(id: int) -> WorkoutOut:
    if id < 0:
        raise HTTPException(status_code=400, detail="Invalid ID")
    item = WORKOUTS.get(id)
    if item is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    if item.archived:
        raise HTTPException(status_code=410, detail="Workout archived")
    return item


# Part 5: DELETE - archived
@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Archive a workout",
    description=(
        "Marks workout as archived. Returns 204 if archived, "
        "404 if not found, 410 if already archived, 400 if id invalid."
    ),
)
def delete_workout(id: int) -> None:
    if id < 0:
        raise HTTPException(status_code=400, detail="Invalid ID")
    item = WORKOUTS.get(id)
    if item is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    if item.archived:
        raise HTTPException(status_code=410, detail="Workout archived")
    WORKOUTS[id] = WorkoutOut(**{**item.model_dump(), "archived": True})
    return None


# Part 6: HTML list
@router.get(
    "/html",
    response_class=HTMLResponse,
    summary="HTML list of workouts",
    description="Renders a HTML page with active workouts."
)
def workouts_html(request: Request):
    items = [w for w in WORKOUTS.values() if not w.archived]
    return templates.TemplateResponse(
        "workouts/list.html",
        {"request": request, "items": items}
    )


# Part 6: HTML detail
@router.get(
    "/{id}/html",
    response_class=HTMLResponse,
    name="workouts_html_detail",
    summary="HTML workout detail",
    description="Renders a HTML page with workout details."
)
def workout_detail_html(request: Request, id: int):
    if id < 0:
        raise HTTPException(status_code=400, detail="Invalid ID")
    item = WORKOUTS.get(id)
    if item is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    if item.archived:
        raise HTTPException(status_code=410, detail="Workout archived")
    return templates.TemplateResponse(
        "workouts/detail.html",
        {"request": request, "item": item}
    )
