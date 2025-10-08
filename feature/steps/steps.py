from behave import given, when, then
import requests
from utilities.configuration import getconfig
from utilities.resorces import ApiResources
from utilities.payload import addBookPayload, deleteBookPayload

# This 'context' object is used by behave to share state between steps.

@given('url add book')
def step_impl_add_book_setup(context):
    context.url = getconfig()['API']['Endpoint'] + ApiResources.addBook
    context.payload = addBookPayload(892,"John foe")
    context.headers = {"Content-Type": "applicion/json"}

@when('we execute the PostAPI method')
def step_impl_add_book_execute(context):
    context.response = requests.post(context.url, json=context.payload, headers=context.headers)

@then('the response status code should be 200')
def step_impl_add_book_validate(context):
    assert context.response.status_code == 200, "Expected status code 200, but got {context.response.status_code}"
    response_json = context.response.json()
    assert response_json.get('Msg') == 'successfully added'
    context.book_id = response_json.get('ID')
    print(f"Book added with ID: {context.book_id}")
    



@given('Add multiple Books with isbn {isbn} and author name {name}')
def step_impl_add_book_setup(context):
    context.url = getconfig()['API']['Endpoint'] + ApiResources.addBook
    context.payload = addBookPayload(context.isbn,context.name)
    context.headers = {"Content-Type": "application/json"}

@when('we execute the addBook PostAPI method')
def step_impl_add_book_execute(context):
    context.response = requests.post(context.url, json=context.payload, headers=context.headers)

# @then('the response status code should be {statuscode:d}')
# def step_impl_add_book_validate(context):
#     assert context.response.status_code == 200, "Expected status code 200, but got {context.response.status_code}"
#     response_json = context.response.json()
#     assert response_json.get('Msg') == 'successfully added'
#     context.book_id = response_json.get('ID')
#     print(f"Book added with ID: {context.book_id}")
    
