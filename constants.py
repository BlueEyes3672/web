"""Shared domain constants for the expert system."""

PURPOSE_GAMING = "Gaming"
PURPOSE_OFFICE = "Văn phòng"
PURPOSE_PROGRAMMING = "Lập trình"
PURPOSE_DESIGN = "Đồ họa/Thiết kế"
PURPOSE_STUDENT = "Học tập"

CATEGORY_GAMING = "Gaming"
CATEGORY_OFFICE = "Office"
CATEGORY_PROGRAMMING = "Programming"
CATEGORY_DESIGN = "Design"
CATEGORY_STUDENT = "Student"

GPU_DEDICATED = "Rời"
GPU_NONE = "Không"

DEFAULT_CF = 0.5
MIN_DISPLAY_CF = 0.0
MAX_RUNNERS = 3

FORM_FIELDS = (
    "purpose",
    "budget",
    "ram",
    "gpu",
    "screen",
    "battery",
    "brand",
)
