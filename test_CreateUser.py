import requests
import json
import jsonpath
import pytest

#API URL AND HEADER
url = "https://reqres.in/api/users"
headers = {'x-api-key' : 'reqres-free-v1'}

#INPUT FILES
json_file1 = "C:/Users/A486579/Python/Project/PyTestLearning/AutomationCases/POST_Request/CreateUser.json"

#@pytest.fixture(scope='module')
#def start_exec() :
#    global file
#    file = open(json_file1,'r')

@pytest.mark.smoke
def test_create_new_user():
    #READ INPUT JSON FILE
    file = open(json_file1, 'r')
    json_input = file.read()
    request_json = json.loads(json_input)
    #MAKE POST REQUEST WITH JSON INPUT BODY
    response = requests.post(url, headers=headers, json=request_json)
    assert response.status_code == 201

@pytest.mark.sanity
def test_create_other_user():
    #READ INPUT JSON FILE
    file = open(json_file1, 'r')
    json_input = file.read()
    request_json = json.loads(json_input)
    #MAKE POST REQUEST WITH JSON INPUT BODY
    response = requests.post(url, headers=headers, json=request_json)
    assert response.status_code == 201
