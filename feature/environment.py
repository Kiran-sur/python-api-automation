from behave import given, when, then
import requests
from utilities.configuration import getconfig
from utilities.resorces import ApiResources
from utilities.payload import deleteBookPayload
from feature.steps.steps import step_impl_add_book_setup, step_impl_add_book_execute, step_impl_add_book_validate

def after_scenario(context, scenario):
    if "addbook" in scenario.tags:
        if hasattr(context, 'book_id') and context.book_id:
            print(f"\n--- Teardown: Deleting book with ID: {context.book_id} ---")
            delete_url = getconfig()['API']['Endpoint'] + ApiResources.deleteBook
            headers = {"Content-Type": "application/json"}

            delete_response = requests.post(
                delete_url,
                json=deleteBookPayload(context.book_id),
                headers=headers,
            )

            assert delete_response.status_code == 200
            print(f"Teardown successful: {delete_response.json().get('msg')}")

