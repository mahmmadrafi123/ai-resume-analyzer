import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.utils.file_parser import validate_file
from app.database.db_setup import create_tables, create_connection

# ================================
# POSITIVE TEST CASES
# ================================

def test_database_connection():
    """Positive: Database connection working?"""
    conn = create_connection()
    assert conn is not None
    conn.close()
    print("✅ Test 1 Passed: Database connection working!")

def test_create_tables():
    """Positive: Tables created successfully?"""
    try:
        create_tables()
        print("✅ Test 2 Passed: Tables created successfully!")
    except Exception as e:
        print(f"❌ Test 2 Failed: {e}")

def test_validate_file_none():
    """Negative: None file upload error?"""
    result, message = validate_file(None)
    assert result == False
    assert message == "Please upload a file!"
    print("✅ Test 3 Passed: None file rejected correctly!")

def test_validate_file_wrong_type():
    """Negative: Wrong file type rejected?"""
    class FakeFile:
        name = "resume.txt"
        size = 100
    result, message = validate_file(FakeFile())
    assert result == False
    print("✅ Test 4 Passed: Wrong file type rejected!")

def test_validate_file_empty():
    """Negative: Empty file rejected?"""
    class FakeFile:
        name = "resume.pdf"
        size = 0
    result, message = validate_file(FakeFile())
    assert result == False
    print("✅ Test 5 Passed: Empty file rejected!")

def test_validate_correct_pdf():
    """Positive: Valid PDF accepted?"""
    class FakeFile:
        name = "resume.pdf"
        size = 50000
    result, message = validate_file(FakeFile())
    assert result == True
    print("✅ Test 6 Passed: Valid PDF accepted!")

def test_validate_correct_docx():
    """Positive: Valid DOCX accepted?"""
    class FakeFile:
        name = "resume.docx"
        size = 50000
    result, message = validate_file(FakeFile())
    assert result == True
    print("✅ Test 7 Passed: Valid DOCX accepted!")

# ================================
# RUN ALL TESTS
# ================================
if __name__ == "__main__":
    print("\n🧪 Running All Tests...\n")
    test_database_connection()
    test_create_tables()
    test_validate_file_none()
    test_validate_file_wrong_type()
    test_validate_file_empty()
    test_validate_correct_pdf()
    test_validate_correct_docx()
    print("\n🎉 All Tests Completed!")