from fastapi import APIRouter,status, Response
from typing import Optional

router = APIRouter(
    prefix='/books',
    tags=["Books"]
)

"""Query paramenter"""

@router.get("/all",
        summary="Retrieve all books",
        description="This API Retrieve all books")
def get_all_books(page: int = 1, page_size: Optional[int] = None):
    return {"message": f"All {page_size} blogs on page {page}"}


# @router.get("/all_q")
# def get_all_blogs():
#     return {"message": "List of all blogs"}


# class BlogType(str, Enum):
#     short = "short"
#     story = "story"
#     howto = "howto"


# @router.get("/type/{type}")
# def get_blog_type(type: BlogType):
#     return {"message": f"Blog type {type}"}


# @router.get("/{id}", 
#         status_code=status.HTTP_200_OK, 
#         tags=['id'],
#         summary="Retrieve blog by ID",
#         description="This API retrieve blog by ID")
# def get_blog(id: int, response:Response):
#     if id > 5:
#         response.status_code = status.HTTP_200_OK
#         return {"error": f"Blog with {id} not found"}
#     else:
#         response.status_code = status.HTTP_404_NOT_FOUND
#         return {"message": f"Blog with {id}"}


# # Pydantic for data conversion and formatting
# # Order of function matters


# @router.get("/{id}/comment/{comment_id}",tags=['Comment','id'])
# def get_comment(id: int, comment_id: int, valid: bool, username: Optional[str] = True):
#     """
#     Simulates retrieving a comment of a blog

#     - **id** Mandatory path parameter
#     - **Optional** parameter
#     """
#     return {
#         "message": f"Id = {id}, Comment id = {comment_id}, Is valid = {valid}, Username = {username}"
#     }
