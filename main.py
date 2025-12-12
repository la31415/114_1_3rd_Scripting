# FastAPI 主程式
from fastapi import FastAPI, HTTPException, Query, status
from fastapi.responses import Response
from typing import List
import database
from models import BookCreate, BookResponse

# 建立 FastAPI app
app = FastAPI(
    title="博客來 AI 書籍 API",
    description="期末考專案 - 書籍管理系統",
    version="1.0.0"
)


@app.get("/")
def root():
    """首頁，顯示歡迎訊息"""
    return {"message": "AI Books API"}


@app.get("/books", response_model=List[BookResponse])
def get_books(
    skip: int = Query(0, ge=0, description="跳過幾筆"),
    limit: int = Query(10, ge=1, le=100, description="一次拿幾筆")
):
    """取得書籍列表（有分頁功能）"""
    books = database.get_all_books(skip=skip, limit=limit)
    return books


@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int):
    """用 ID 查詢一本書"""
    book = database.get_book_by_id(book_id)
    
    # 如果找不到書就回傳 404
    if book is None:
        raise HTTPException(
            status_code=404,
            detail=f"找不到 ID 為 {book_id} 的書籍"
        )
    
    return book


@app.post("/books", response_model=BookResponse, status_code=201)
def create_book(book: BookCreate):
    """新增一本書"""
    # 先新增到資料庫
    book_id = database.create_book(
        title=book.title,
        author=book.author,
        publisher=book.publisher,
        price=book.price,
        publish_date=book.publish_date,
        isbn=book.isbn,
        cover_url=book.cover_url
    )
    
    # 再把新增的書籍資料抓出來回傳
    new_book = database.get_book_by_id(book_id)
    return new_book


@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book: BookCreate):
    """更新書籍資料"""
    # 呼叫 database 的 update_book 函式
    success = database.update_book(
        book_id=book_id,
        title=book.title,
        author=book.author,
        publisher=book.publisher,
        price=book.price,
        publish_date=book.publish_date,
        isbn=book.isbn,
        cover_url=book.cover_url
    )
    
    # 如果更新失敗（書不存在）就回傳 404
    if not success:
        raise HTTPException(
            status_code=404,
            detail=f"找不到 ID 為 {book_id} 的書籍"
        )
    
    # 回傳更新後的資料
    updated_book = database.get_book_by_id(book_id)
    return updated_book


@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    """刪除一本書"""
    success = database.delete_book(book_id)
    
    # 如果刪除失敗（書不存在）就回傳 404
    if not success:
        raise HTTPException(
            status_code=404,
            detail=f"找不到 ID 為 {book_id} 的書籍"
        )
    
    # 刪除成功，回傳 204 No Content（不用回傳任何內容）
    return Response(status_code=204)