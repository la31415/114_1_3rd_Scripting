# 博客來 AI 書籍管理 API

期末考專案 - 用 FastAPI + SQLite 做的書籍管理系統

## 專案結構

```
ai-books-api-exam3/
├── imgs/                    # 截圖放這裡
│   ├── start.png           
│   ├── swagger.png         
│   ├── redoc.png           
│   └── postman_test.jpg    
├── main.py                  # 主程式
├── database.py              # 資料庫操作
├── models.py                # Pydantic 模型
├── bokelai.db              # SQLite 資料庫
├── requirements.txt         # 需要安裝的套件
└── README.md               # 說明文件
```

## 怎麼跑起來

### 1. 安裝套件

```bash
pip install -r requirements.txt
```

### 2. 啟動伺服器

```bash
uvicorn main:app --reload
```

然後就可以在 http://127.0.0.1:8000 看到 API 了

## API 功能

| 方法 | 路徑 | 做什麼 | 狀態碼 |
|------|------|------|--------|
| GET | `/` | 首頁 | 200 |
| GET | `/books` | 列出書籍 | 200 |
| GET | `/books/{book_id}` | 查單本書 | 200 / 404 |
| POST | `/books` | 新增書 | 201 |
| PUT | `/books/{book_id}` | 更新書 | 200 / 404 |
| DELETE | `/books/{book_id}` | 刪書 | 204 / 404 |

## 看文件

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 測試方法

### 用 Postman 測

#### 1. 列出所有書

```
GET http://127.0.0.1:8000/books?skip=0&limit=10
```

#### 2. 查單本書

```
GET http://127.0.0.1:8000/books/1
```

#### 3. 新增書

```
POST http://127.0.0.1:8000/books
Content-Type: application/json

{
  "title": "測試書名",
  "author": "測試作者",
  "publisher": "測試出版社",
  "price": 500,
  "publish_date": "2025-12-12",
  "isbn": "9789999999999",
  "cover_url": "https://example.com/cover.jpg"
}
```

#### 4. 更新書

```
PUT http://127.0.0.1:8000/books/1
Content-Type: application/json

{
  "title": "改過的書名",
  "author": "改過的作者",
  "publisher": "改過的出版社",
  "price": 600,
  "publish_date": "2025-12-13",
  "isbn": "9789999999998",
  "cover_url": "https://example.com/new.jpg"
}
```

#### 5. 刪除書

```
DELETE http://127.0.0.1:8000/books/1
```

## 資料庫設定

用 DB Browser for SQLite 建 `bokelai.db`

### 建表

```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    publisher TEXT,
    price INTEGER NOT NULL,
    publish_date TEXT,
    isbn TEXT,
    cover_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 截圖
    1.uvicorn 啟動畫面
    <img src="imgs/start.png" alt="uvicorn 啟動畫面" >
    2.Swagger UI
    <img src="imgs/swagger.png" alt="Swagger UI" >
    3.ReDoc
    <img src="imgs/redoc.png" alt="ReDoc" >
    4.Postman 測試
    <img src="postman_test.jpg" alt="Postman 測試" >
