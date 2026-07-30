from fastapi import FastAPI, HTTPException
import schema
app = FastAPI()
sach_db = {
    "id": 1,
    "ten_sach": "Nhà Giả Kim",
    "tac_gia": "Paulo Coelho",
    "nam_xuat_ban": 1988,
    "so_luong": 5
}

@app.post("/books", response_model=schema.Book)
def create_book(book: schema.Book):
    for i in sach_db:
        if i["id"] == book.id:
            raise HTTPException(
                status_code=400,
                detail=f"Sách có id {book.id} đã tồn tại."
            )
    new_book = book.model_dump()
    sach_db.append(new_book)
    return new_book
@app.get("/books", response_model=list[schema.Book])
def get_all_books():
    return sach_db
@app.get("/books/{book_id}", response_model=schema.Book)
def get_book(book_id: int):
    for i in sach_db:
        if i["id"] == book_id:
            return i
    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy sách với id: {book_id}"
    )
@app.put("/books/{book_id}", response_model=schema.Book)
def update_book(book_id: int, book: schema.Book):
    for index in range(len(sach_db)):
        if sach_db[index]["id"] == book_id:
            update_book = book.model_dump()
            update_book["id"] = book_id
            sach_db[index] = update_book
            return update_book
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy sách"
    )
@app.delete("/books", response_model=schema.Book)
def delete_book(book_id: int):
    for i in sach_db:
        if i["id"] == book_id:
            sach_db.remove(i)
            return i
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy sách"
    )