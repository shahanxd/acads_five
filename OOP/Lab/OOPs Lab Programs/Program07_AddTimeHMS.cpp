#include <iostream>
using namespace std;

class Time {
    int hours, minutes, seconds;
public:
    void getTime() {
        cout << "Enter hours, minutes and seconds: ";
        cin >> hours >> minutes >> seconds;
    }
    Time add(Time t) {
        Time r;
        r.seconds = seconds + t.seconds;
        r.minutes = minutes + t.minutes + r.seconds / 60;
        r.seconds %= 60;
        r.hours = hours + t.hours + r.minutes / 60;
        r.minutes %= 60;
        return r;
    }
    void display() {
        cout << hours << " hours " << minutes << " minutes " << seconds << " seconds" << endl;
    }
};

int main() {
    Time t1, t2, t3;
    cout << "First time" << endl;
    t1.getTime();
    cout << "Second time" << endl;
    t2.getTime();
    t3 = t1.add(t2);
    cout << "\nSum: ";
    t3.display();
    return 0;
}
