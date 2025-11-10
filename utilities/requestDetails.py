import json
import logging
from utilities.configuration import  gettoken, getheaders, getjiradomain

def createJiraRequest(context: object,resource: str):
    context.url = getjiradomain() + resource
    context.headers = getheaders()
    context.auth = gettoken()
    logging.info(f"Set Jira API URL: {context.url}")
    print(f"Set Jira API URL: {context.url}")
    return (context.url, context.auth, context.headers)