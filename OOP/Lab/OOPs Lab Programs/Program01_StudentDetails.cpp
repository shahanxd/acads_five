#include <iostream>
#include <string>
using namespace std;

class Student {
    string name;
    int rollNo;
    float marks;
public:
    void getData() {
        cout << "Enter name: ";
        getline(cin >> ws, name);
        cout << "Enter roll number: ";
        cin >> rollNo;
        cout << "Enter marks: ";
        cin >> marks;
    }
    void display() {
        cout << "\nName: " << name << "\nRoll No: " << rollNo << "\nMarks: " << marks << endl;
    }
};

int main() {
    Student s;
    s.getData();
    s.display();
    return 0;
}
