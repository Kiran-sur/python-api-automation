
import configparser

def getconfig():
        config = configparser.RawConfigParser()
        config.read("utilities/properties.ini")
        return config


def gettoken():
        config = getconfig()
        email = config['JIRA']['EMAIL']
        api_key = config['JIRA']['API_TOKEN']
        return (email,api_key)


def getheaders():
        headers = {
                'Accept': 'application/json',
                'Content-Type': 'application/json'
}
        return headers

def getjiradomain():
        config = getconfig()
        domain = config['JIRA']['JIRA_DOMAIN']
        return domain

def jiraIssueID(issueID: str):
        return issueID



