#include <iostream>
#include <string>
using namespace std;

class University {
    string name;
    string location;
    int established;
    int departments;
    int students;
public:
    void getData() {
        cout << "Enter university name: ";
        getline(cin, name);
        cout << "Enter location: ";
        getline(cin, location);
        cout << "Enter year of establishment: ";
        cin >> established;
        cout << "Enter number of departments: ";
        cin >> departments;
        cout << "Enter number of students: ";
        cin >> students;
    }
    void display() {
        cout << "\nUniversity: " << name << endl;
        cout << "Location: " << location << endl;
        cout << "Established: " << established << endl;
        cout << "Departments: " << departments << endl;
        cout << "Students: " << students << endl;
        cout << "Average students per department: " << (float)students / departments << endl;
    }
};

int main() {
    University u;
    u.getData();
    u.display();
    return 0;
}
