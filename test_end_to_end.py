import requests
import json
import jsonpath


BASE_URL="https://thetestingworldapi.com/"
FILE_PATH="C:/Users/A486579/Python/Project/TestCases"

saved_id = 0

def test_Add_new_data() :
    global saved_id
    API_URL = BASE_URL+"/api/studentsDetails"
    s_file_name = FILE_PATH+"/RequestJson.json"
    s_f = open(s_file_name,'r')
    request_json = json.loads(s_f.read())
    response = requests.post(API_URL, request_json)
    id = jsonpath.jsonpath(response.json(),'id')
    print("\nID:")
    print(id[0])
    saved_id = int(id[0])

    TECH_API_URL=BASE_URL+"api/technicalskills"
    t_file_name = FILE_PATH+"/StudentSkills.json"
    t_f = open(t_file_name,'r')
    request_json = json.loads(t_f.read())
    request_json['id'] = saved_id
    request_json['st_id'] = id[0]
    response = requests.post(TECH_API_URL,request_json)
    print("\nTECHNICAL SKILLS")
    print(response.text)

    ADDRESS_API_URL=BASE_URL+"api/addresses"
    a_file_name = FILE_PATH+"/address.json"
    a_f = open(a_file_name,'r')
    request_json = json.loads(a_f.read())
    request_json['stId'] = id[0]
    response = requests.post(ADDRESS_API_URL,request_json)
    print("\nADDRESS:")
    print(response.text)
    
    FINAL_DET_API = BASE_URL+"api/FinalStudentDetails/"+str(saved_id)
    print("\nFINAL DETAILS API")
    print(FINAL_DET_API)
    response = requests.get(FINAL_DET_API)
    print("\nALL STUDENT INFO")
    print(response.text)









    




    
