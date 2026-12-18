#include <iostream>
#include <string>
using namespace std;

class Course {
    string code;
    string title;
    int credits;
    int capacity;
    int enrolled;
public:
    Course() { enrolled = 0; }
    void setCourse(string c, string t, int cr, int cap) {
        code = c;
        title = t;
        credits = cr;
        capacity = cap;
    }
    string getCode() { return code; }
    int getCredits() { return credits; }
    bool enroll() {
        if (enrolled >= capacity)
            return false;
        enrolled++;
        return true;
    }
    void display() {
        cout << code << "\t" << title << "\t" << credits << "\t" << enrolled << "/" << capacity << endl;
    }
};

class Student {
    string name;
    int rollNo;
    string courses[10];
    int count;
    int totalCredits;
public:
    Student(string n, int r) {
        name = n;
        rollNo = r;
        count = 0;
        totalCredits = 0;
    }
    void enrollIn(Course &c) {
        for (int i = 0; i < count; i++)
            if (courses[i] == c.getCode()) {
                cout << "Already enrolled in " << c.getCode() << endl;
                return;
            }
        if (c.enroll()) {
            courses[count++] = c.getCode();
            totalCredits += c.getCredits();
            cout << name << " enrolled in " << c.getCode() << endl;
        } else
            cout << c.getCode() << " is full" << endl;
    }
    void display() {
        cout << "\nName: " << name << "\nRoll No: " << rollNo << "\nCourses: ";
        for (int i = 0; i < count; i++)
            cout << courses[i] << " ";
        cout << "\nTotal Credits: " << totalCredits << endl;
    }
};

int main() {
    Course c[3];
    c[0].setCourse("CS101", "OOP", 4, 2);
    c[1].setCourse("CS102", "DBMS", 3, 2);
    c[2].setCourse("CS103", "Networks", 3, 1);
    string name;
    int roll, n, ch;
    cout << "Enter student name and roll number: ";
    cin >> name >> roll;
    Student s(name, roll);
    cout << "\nAvailable courses\nNo\tCode\tTitle\tCredits\tSeats" << endl;
    for (int i = 0; i < 3; i++) {
        cout << i + 1 << "\t";
        c[i].display();
    }
    cout << "\nHow many courses to enroll in: ";
    cin >> n;
    for (int i = 0; i < n; i++) {
        cout << "Enter course number (1-3): ";
        cin >> ch;
        if (ch >= 1 && ch <= 3)
            s.enrollIn(c[ch - 1]);
        else
            cout << "Invalid choice" << endl;
    }
    s.display();
    return 0;
}
