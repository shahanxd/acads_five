#include <iostream>
using namespace std;

class DB;

class DM {
    int metres;
    float centimetres;
public:
    void getData() {
        cout << "Enter distance in metres and centimetres: ";
        cin >> metres >> centimetres;
    }
    void display() {
        cout << metres << " m " << centimetres << " cm" << endl;
    }
    friend DM add(DM m, DB b);
};

class DB {
    int feet;
    float inches;
public:
    void getData() {
        cout << "Enter distance in feet and inches: ";
        cin >> feet >> inches;
    }
    void display() {
        cout << feet << " ft " << inches << " in" << endl;
    }
    friend DM add(DM m, DB b);
};

DM add(DM m, DB b) {
    float totalCm = m.metres * 100 + m.centimetres + (b.feet * 12 + b.inches) * 2.54;
    DM r;
    r.metres = (int)(totalCm / 100);
    r.centimetres = totalCm - r.metres * 100;
    return r;
}

int main() {
    DM m;
    DB b;
    m.getData();
    b.getData();
    DM r = add(m, b);
    cout << "\nDM: ";
    m.display();
    cout << "DB: ";
    b.display();
    cout << "Sum: ";
    r.display();
    return 0;
}
