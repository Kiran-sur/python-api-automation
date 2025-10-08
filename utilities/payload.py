def addBookPayload(isbn,name):
    body = {"name": "Learn Appium Automation with Java", "isbn": isbn, "aisle": "460", "author": name}
    return body


def deleteBookPayload(bookId):
    body = {"ID": bookId}
    return body