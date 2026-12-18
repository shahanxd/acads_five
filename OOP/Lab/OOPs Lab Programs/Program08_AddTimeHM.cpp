#include <iostream>
using namespace std;

class Time {
    int hours, minutes;
public:
    Time() { hours = 0; minutes = 0; }
    Time(int h, int m) { hours = h; minutes = m; }
    void getTime() {
        cout << "Enter hours and minutes: ";
        cin >> hours >> minutes;
    }
    void sum(Time t1, Time t2) {
        minutes = t1.minutes + t2.minutes;
        hours = t1.hours + t2.hours + minutes / 60;
        minutes %= 60;
    }
    void display() {
        cout << hours << " hours " << minutes << " minutes" << endl;
    }
};

int main() {
    Time t1, t2, t3;
    cout << "First time" << endl;
    t1.getTime();
    cout << "Second time" << endl;
    t2.getTime();
    t3.sum(t1, t2);
    cout << "\nSum: ";
    t3.display();
    return 0;
}
