#include <iostream>
#include <string>
using namespace std;

class Person {
protected:
    string name;
    int age;
public:
    void getPerson() {
        cout << "Enter name and age: ";
        cin >> name >> age;
    }
    void showPerson() {
        cout << "Name: " << name << "\nAge: " << age << endl;
    }
};

class Student : public Person {
    int rollNo;
    float marks;
public:
    void getStudent() {
        getPerson();
        cout << "Enter roll number and marks: ";
        cin >> rollNo >> marks;
    }
    void showStudent() {
        showPerson();
        cout << "Roll No: " << rollNo << "\nMarks: " << marks << endl;
        cout << "Grade: " << (marks >= 90 ? 'A' : marks >= 75 ? 'B' : marks >= 60 ? 'C' : marks >= 40 ? 'D' : 'F') << endl;
    }
};

int main() {
    Student s;
    s.getStudent();
    cout << "\nStudent Details" << endl;
    s.showStudent();
    return 0;
}
