# Pydantic 資料模型
from pydantic import BaseModel, Field
from typing import Optional

# 用來接收新增/更新書籍的資料
class BookCreate(BaseModel):
    """新增或更新書籍的資料格式"""
    title: str
    author: str
    publisher: Optional[str] = None
    price: int = Field(gt=0)  # 價格一定要大於0
    publish_date: Optional[str] = None
    isbn: Optional[str] = None
    cover_url: Optional[str] = None


# 用來回傳書籍資料給前端
class BookResponse(BaseModel):
    """回傳書籍資料的格式"""
    id: int
    title: str
    author: str
    publisher: Optional[str]
    price: int
    publish_date: Optional[str]
    isbn: Optional[str]
    cover_url: Optional[str]
    created_at: str