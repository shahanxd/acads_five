#include <iostream>
using namespace std;

class Distance {
    int feet;
    float inches;
public:
    Distance() { feet = 0; inches = 0; }
    Distance(int f, float i) { feet = f; inches = i; }
    void getDistance() {
        cout << "Enter feet and inches: ";
        cin >> feet >> inches;
    }
    Distance add(Distance d) {
        Distance r;
        r.inches = inches + d.inches;
        r.feet = feet + d.feet;
        while (r.inches >= 12) {
            r.inches -= 12;
            r.feet++;
        }
        return r;
    }
    void display() {
        cout << feet << " feet " << inches << " inches" << endl;
    }
};

int main() {
    Distance d1, d2, d3;
    cout << "First distance" << endl;
    d1.getDistance();
    cout << "Second distance" << endl;
    d2.getDistance();
    d3 = d1.add(d2);
    cout << "\nSum: ";
    d3.display();
    return 0;
}
