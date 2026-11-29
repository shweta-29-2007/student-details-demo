
from student import student_details

def test_student_details():
    result = student_details(
        "Rahul",
        "101",
        "ABC College",
        "Bangalore",
        "rahul@gmail.com"
    )

    expected_student = {
        "name": "Rahul",
        "usn": "101",
        "college": "ABC College",
        "city": "Bangalore",
        "email": "rahul@gmail.com"
    }

    assert result == expected_student
