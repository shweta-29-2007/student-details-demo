from student import student_details

def test_student_details():
    result = student_details("Rahul", "101", "ABC College", "Bangalore")

    expected_student = {
        "name": "Rahul",
        "usn": "101",
        "college": "ABC College",
        "city": "Bangalore"
    }

    assert result == expected_student