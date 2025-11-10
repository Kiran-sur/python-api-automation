Feature: Jira API functionality

    Scenario: Successfully get all projects from Jira
        Given a valid Jira API endpoint and credentials
        When I request all projects
        Then the response should contain a list of projects

    Scenario: Successfully add issue to a project
        Given a valid Jira API endpoint and credentials for adding issue
        When I request to add an issue to a project
        Then the issue should be successfully created in the project

    Scenario: Successfully delete issue to a project
        Given a valid Jira API endpoint and credentials for deleting issue
        When I request to delete  issue from  a project
        Then the issue should be successfully deleted in the project