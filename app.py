from flask import Flask, render_template, request, redirect, abort
from datetime import date

from database import (
    init_db,
    get_books,
    get_book,
    add_book,
    update_book,
    delete_book
)

app = Flask(__name__)

init_db()


def validate_book(form):
    title = form.get("title", "").strip()
    author = form.get("author", "").strip()
    year = form.get("year", "")
    genre = form.get("genre", "").strip()

    if not title or not author or not genre:
        raise ValueError("Заполните все поля")

    try:
        year = int(year)
    except ValueError:
        raise ValueError("Некорректный год издания")

    if not 1 <= year <= date.today().year:
        raise ValueError("Некорректный год издания")

    return title, author, year, genre


@app.route("/")
def index():
    books = get_books()

    return render_template(
        "index.html",
        books=books
    )


@app.route("/add", methods=["GET", "POST"])
def add():

    if request.method == "POST":

        try:
            title, author, year, genre = validate_book(
                request.form
            )

        except ValueError as error:
            return render_template(
                "add.html",
                error=str(error),
                current_year=date.today().year
            ), 400

        add_book(title, author, year, genre)

        return redirect("/")

    return render_template(
        "add.html",
        current_year=date.today().year
    )


@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit(book_id):

    book = get_book(book_id)

    if book is None:
        abort(404)

    if request.method == "POST":

        try:
            title, author, year, genre = validate_book(
                request.form
            )

        except ValueError as error:
            return render_template(
                "edit.html",
                book=book,
                error=str(error),
                current_year=date.today().year
            ), 400

        update_book(
            book_id,
            title,
            author,
            year,
            genre
        )

        return redirect("/")

    return render_template(
        "edit.html",
        book=book,
        current_year=date.today().year
    )


@app.route("/delete/<int:book_id>", methods=["POST"])
def delete(book_id):

    if get_book(book_id) is None:
        abort(404)

    delete_book(book_id)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)