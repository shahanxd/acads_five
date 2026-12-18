#include <iostream>
#include <string>
using namespace std;

class Employee {
    int id;
    string name;
    double salary;
    static int count;
    static double totalSalary;
public:
    void getData() {
        cout << "Enter id, name and salary: ";
        cin >> id >> name >> salary;
        count++;
        totalSalary += salary;
    }
    void display() {
        cout << id << "\t" << name << "\t" << salary << endl;
    }
    static void showStats() {
        cout << "\nTotal employees: " << count << endl;
        cout << "Total salary: " << totalSalary << endl;
        if (count > 0)
            cout << "Average salary: " << totalSalary / count << endl;
    }
};

int Employee::count = 0;
double Employee::totalSalary = 0;

int main() {
    int n;
    cout << "Enter number of employees: ";
    cin >> n;
    Employee e[50];
    for (int i = 0; i < n; i++) {
        cout << "Employee " << i + 1 << endl;
        e[i].getData();
    }
    cout << "\nID\tName\tSalary" << endl;
    for (int i = 0; i < n; i++)
        e[i].display();
    Employee::showStats();
    return 0;
}
