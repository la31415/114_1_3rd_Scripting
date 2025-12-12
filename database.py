# 資料庫操作函式
import sqlite3
from typing import Optional


def get_db_connection() -> sqlite3.Connection:
    """取得資料庫連線"""
    conn = sqlite3.connect('bokelai.db')
    conn.row_factory = sqlite3.Row  # 讓查詢結果可以用欄位名稱存取
    return conn


def get_all_books(skip: int = 0, limit: int = 10) -> list[dict]:
    """取得所有書籍（分頁功能）"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 用 LIMIT 和 OFFSET 做分頁
    cursor.execute(
        'SELECT * FROM books ORDER BY id LIMIT ? OFFSET ?',
        (limit, skip)
    )
    
    rows = cursor.fetchall()
    conn.close()
    
    # 把每一筆資料轉成 dict
    result = []
    for row in rows:
        result.append(dict(row))
    return result


def get_book_by_id(book_id: int) -> dict | None:
    """用 ID 查詢單一書籍"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM books WHERE id = ?', (book_id,))
    row = cursor.fetchone()
    conn.close()
    
    # 如果有找到就回傳，沒找到回傳 None
    if row:
        return dict(row)
    else:
        return None


def create_book(
    title: str,
    author: str,
    publisher: str | None,
    price: int,
    publish_date: str | None,
    isbn: str | None,
    cover_url: str | None
) -> int:
    """新增一本書，回傳新書的 ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        '''INSERT INTO books (title, author, publisher, price, publish_date, isbn, cover_url)
           VALUES (?, ?, ?, ?, ?, ?, ?)''',
        (title, author, publisher, price, publish_date, isbn, cover_url)
    )
    
    book_id = cursor.lastrowid  # 取得剛插入的 ID
    conn.commit()
    conn.close()
    
    return book_id


def update_book(
    book_id: int,
    title: str,
    author: str,
    publisher: str | None,
    price: int,
    publish_date: str | None,
    isbn: str | None,
    cover_url: str | None
) -> bool:
    """更新書籍資料，成功回傳 True"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        '''UPDATE books 
           SET title = ?, author = ?, publisher = ?, price = ?, 
               publish_date = ?, isbn = ?, cover_url = ?
           WHERE id = ?''',
        (title, author, publisher, price, publish_date, isbn, cover_url, book_id)
    )
    
    affected_rows = cursor.rowcount  # 檢查有沒有更新到資料
    conn.commit()
    conn.close()
    
    # 有更新到就回傳 True
    if affected_rows > 0:
        return True
    else:
        return False


def delete_book(book_id: int) -> bool:
    """刪除書籍，成功回傳 True"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
    
    affected_rows = cursor.rowcount
    conn.commit()
    conn.close()
    
    if affected_rows > 0:
        return True
    else:
        return False