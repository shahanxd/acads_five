#include <iostream>
using namespace std;

class Date {
    int day, month, year;
public:
    void getDate() {
        cout << "Enter date (dd mm yyyy): ";
        cin >> day >> month >> year;
    }
    bool isLeap() {
        return (year % 4 == 0 && year % 100 != 0) || year % 400 == 0;
    }
    bool isValid() {
        int days[] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        if (year < 1 || month < 1 || month > 12 || day < 1)
            return false;
        if (month == 2 && isLeap())
            return day <= 29;
        return day <= days[month - 1];
    }
    bool operator==(Date d) {
        return day == d.day && month == d.month && year == d.year;
    }
    bool operator<(Date d) {
        if (year != d.year) return year < d.year;
        if (month != d.month) return month < d.month;
        return day < d.day;
    }
    bool operator>(Date d) {
        return d < *this;
    }
    void display() {
        cout << day << "/" << month << "/" << year;
    }
};

int main() {
    Date d1, d2;
    cout << "First date" << endl;
    d1.getDate();
    cout << "Second date" << endl;
    d2.getDate();
    if (!d1.isValid() || !d2.isValid()) {
        if (!d1.isValid()) { d1.display(); cout << " is invalid" << endl; }
        if (!d2.isValid()) { d2.display(); cout << " is invalid" << endl; }
        return 0;
    }
    cout << "\nBoth dates are valid" << endl;
    d1.display();
    if (d1 == d2)
        cout << " is equal to ";
    else if (d1 < d2)
        cout << " is earlier than ";
    else
        cout << " is later than ";
    d2.display();
    cout << endl;
    return 0;
}
