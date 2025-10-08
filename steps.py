from behave import given, when, then
import requests
from utilities.configuration import getconfig
from utilities.resorces import ApiResources
from utilities.payload import addBookPayload, deleteBookPayload

# This 'context' object is used by behave to share state between steps.

@given('the book details which needs to be added to Library')
def step_impl_add_book_setup(context):
    """
    Sets up the URL and payload for adding a new book.
    """
    context.url = getconfig()['API']['Endpoint'] + ApiResources.addBook
    # Assuming addBookPayload(isbn, aisle) from other files.
    # The original call was likely a bug, missing the isbn.
    context.payload = addBookPayload("default_isbn", "590")
    context.headers = {"Content-Type": "application/json"}

@when('we execute the "addBook" PostAPI method')
def step_impl_add_book_execute(context):
    """
    Executes the POST request to add the book.
    """
    context.response = requests.post(context.url, json=context.payload, headers=context.headers)

@then('the book is successfully added')
def step_impl_add_book_validate(context):
    """
    Validates that the book was added successfully and stores the new book ID.
    """
    assert context.response.status_code == 200, f"Expected status code 200, but got {context.response.status_code}"
    response_json = context.response.json()
    # Assuming the success message is 'successfully added'
    assert response_json.get('Msg') == 'successfully added'
    context.book_id = response_json.get('ID')
    print(f"Book added with ID: {context.book_id}")

@given('a book exists with a known ID')
def step_impl_delete_book_setup(context):
    """
    Ensures a book exists to be deleted.
    This step assumes a book ID is already in the context from a previous step.
    If not, it would be good practice to add one here to make the test independent.
    """
    if not hasattr(context, 'book_id'):
        raise AssertionError("Book ID not found in context. Please run the 'add book' scenario first.")
    print(f"Using book with ID: {context.book_id} for deletion.")

@when('we execute the "deleteBook" PostAPI method')
def step_impl_delete_book_execute(context):
    """
    Executes the POST request to delete the book using its ID.
    """
    context.url = getconfig()['API']['Endpoint'] + ApiResources.deleteBook
    context.payload = deleteBookPayload(context.book_id)
    context.headers = {"Content-Type": "application/json"}
    context.response = requests.post(context.url, json=context.payload, headers=context.headers)

@then('the book is successfully deleted')
def step_impl_delete_book_validate(context):
    """
    Validates that the book was deleted successfully.
    """
    assert context.response.status_code == 200, f"Expected status code 200, but got {context.response.status_code}"
    response_json = context.response.json()
    assert "successfully deleted" in response_json.get('msg', '').lower()
    print(f"Book with ID {context.book_id} was deleted successfully.")

@given('the book details for isbn "{isbn}"')
def step_impl_add_book_setup_isbn(context, isbn):
    """
    Sets up the URL and payload for adding a new book with a specific ISBN.
    """
    context.url = getconfig()['API']['Endpoint'] + ApiResources.addBook
    # Assuming addBookPayload(isbn, aisle) and using a default aisle.
    context.payload = addBookPayload(isbn, "590")
    context.headers = {"Content-Type": "application/json"}

@then('the response status code should be {status_code:d}')
def step_impl_validate_status_code(context, status_code):
    """
    Validates the HTTP status code of the response.
    """
    assert context.response.status_code == status_code, f"Expected status code {status_code}, but got {context.response.status_code}"