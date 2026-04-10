import urllib.request
import urllib.parse
from http.cookiejar import CookieJar

cj = CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

# First login
login_data = urllib.parse.urlencode({'username': 'admin', 'role': 'ADMIN', 'csrfmiddlewaretoken': 'fake'}).encode('utf-8')
try:
    req = urllib.request.Request('http://127.0.0.1:8000/login/', data=login_data, method='POST')
    opener.open(req)
except Exception as e:
    print(f"Login failed: {e}")

# Hit admin_case_list
try:
    resp = opener.open('http://127.0.0.1:8000/admin_manage/cases/')
    print("Cases Status:", resp.getcode())
except urllib.error.HTTPError as e:
    print("Cases Status:", e.code)
    with open('cases_error.html', 'wb') as f:
        f.write(e.read())

# Hit admin_doctor_reassign (assume doctor id 2 or 3)
try:
    resp = opener.open('http://127.0.0.1:8000/admin_manage/doctors/2/reassign/')
    print("Reassign Status:", resp.getcode())
except urllib.error.HTTPError as e:
    print("Reassign Status:", e.code)
    with open('reassign_error.html', 'wb') as f:
        f.write(e.read())
