# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn to build and test a REST API with FastAPI by creating endpoints for a small in-memory library catalog.

## 📝 Tasks

### 🛠️ Set Up the API

#### Description
Create a FastAPI application that provides a root endpoint and a list of library books.

#### Requirements
Completed program should:

- Import and create a `FastAPI` application.
- Return a welcome message from a `GET /` endpoint.
- Store a small list of book dictionaries in memory.
- Return all books from a `GET /books` endpoint.

### 🛠️ Retrieve a Book

#### Description
Add an endpoint that accepts a book ID and returns the matching book.

#### Requirements
Completed program should:

- Define a `GET /books/{book_id}` endpoint.
- Return the matching book from the in-memory list.
- Return an HTTP 404 status with a helpful detail message when the ID does not exist.
- Use FastAPI's `HTTPException` for missing books.

### 🛠️ Create a Book

#### Description
Use a Pydantic model to validate and add new books to the library catalog.

#### Requirements
Completed program should:

- Define a Pydantic model for book data with `title`, `author`, and `year` fields.
- Add a `POST /books` endpoint that accepts the model.
- Assign each new book a unique integer ID.
- Return the newly created book.

### 🛠️ Update and Delete Books

#### Description
Complete the API with endpoints that update and remove books.

#### Requirements
Completed program should:

- Add a `PUT /books/{book_id}` endpoint that updates an existing book.
- Add a `DELETE /books/{book_id}` endpoint that removes an existing book.
- Return HTTP 404 responses for IDs that do not exist in either operation.
- Run and test the API with `uvicorn` and FastAPI's interactive documentation.
