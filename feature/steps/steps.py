
import json
from behave import given, when, then
import requests
from utilities.configuration import  jiraIssueID
from utilities.payload import createJiraIssuePayload
import logging
from utilities.requestDetails import createJiraRequest
from utilities.shared_data import storage


# This 'context' object is used by behave to share state between steps.


@given('a valid Jira API endpoint and credentials')
def step_given_valid_jira_endpoint_and_creds(context):
    context.url, context.auth, context.headers= createJiraRequest(context, '/rest/api/3/project')
    logging.info("Set Jira API URL: " + str(context.url))
    print(f"Set Jira API URL: {context.url}")

@when('I request all projects')
def step_when_request_all_projects(context):
    logging.info("Sending GET request to Jira API to fetch projects...")
    context.response = requests.get(context.url, auth=context.auth, headers=context.headers)
    logging.info(f"Received response with status code: {context.response.status_code}")
    print(f"Received response with status code: {context.response.status_code}")

@then('the response should contain a list of projects')
def step_then_response_contains_projects(context):
    projects = context.response.json()
    logging.info(f"Number of projects received: {len(projects) if isinstance(projects, list) else 'N/A'}")
    assert isinstance(projects, list), "Response is not a list"
    assert len(projects) > 0, "No projects found in the response"

######################################################################################

@given('a valid Jira API endpoint and credentials for adding issue')
def step_given_valid_jira_endpoint_and_creds(context):
    context.url, context.auth, context.headers= createJiraRequest(context,'/rest/api/3/issue')
    context.payload = createJiraIssuePayload("SCRUM", "Sample Issue from API test1", "This is a sample issue created via Jira API 2","Task")
    logging.info(f"Set Jira API URL: {context.url}")
    print(f"Set Jira API URL: {context.url}")

@when('I request to add an issue to a project')
def step_when_request_all_projects(context):
      logging.info("Sending POST request to Jira API to create an issue...")
      context.response = requests.post(context.url, auth=context.auth, headers=context.headers,data= json.dumps(context.payload))
      logging.info(f"Received response with status code: {context.response.status_code}")
      print(f"Received response with status code: {context.response.status_code}")


@then('the issue should be successfully created in the project')
def step_then_response_contains_projects(context):
        response_json = context.response.json()
        logging.info(f"Response JSON: {response_json}")
        assert context.response.status_code == 201, f"Expected status code 201, but got {context.response.status_code}"
        assert 'id' in response_json, "Issue ID not found in the response"
        # Store the created issue ID in our shared storage
        storage['created_issue_id'] = response_json['id']
        print(f"Issue created with ID: {response_json['id']}")

#############################################################################################################################

@given('a valid Jira API endpoint and credentials for deleting issue')

def step_given_valid_jira_endpoint_and_creds(context):
    # Retrieve the issue ID from shared storage
    issue_id = storage.get('created_issue_id')
    assert issue_id, "Issue ID not found in shared storage. Ensure the 'create issue' scenario ran first."
    context.url, context.auth, context.headers= createJiraRequest(context, f'/rest/api/3/issue/{issue_id}')
    logging.info(f"Set Jira API URL: {context.url}")
    print(f"Set Jira API URL: {context.url}")

@when('I request to delete  issue from  a project')
def step_when_request_all_projects(context):
      logging.info("Sending GET request to Jira API to fetch projects...")
      context.response = requests.delete(context.url, auth=context.auth, headers=context.headers)


@then('the issue should be successfully deleted in the project')
def step_then_response_contains_projects(context):
        logging.info(f"Response Status Code: {context.response.status_code}")
        assert context.response.status_code == 204, f"Expected status code 204, but got {context.response.status_code}"
        print("Issue successfully deleted.")