#include <iostream>
using namespace std;

const double RATE = 83.0;

class USD;

class INR {
    double amount;
public:
    INR(double a = 0) { amount = a; }
    void display() { cout << "Rs " << amount << endl; }
    friend INR addINR(INR r, USD d);
    friend USD addUSD(INR r, USD d);
};

class USD {
    double amount;
public:
    USD(double a = 0) { amount = a; }
    void display() { cout << "$ " << amount << endl; }
    friend INR addINR(INR r, USD d);
    friend USD addUSD(INR r, USD d);
};

INR addINR(INR r, USD d) {
    return INR(r.amount + d.amount * RATE);
}

USD addUSD(INR r, USD d) {
    return USD(r.amount / RATE + d.amount);
}

int main() {
    double a, b;
    cout << "Enter amount in INR: ";
    cin >> a;
    cout << "Enter amount in USD: ";
    cin >> b;
    INR r(a);
    USD d(b);
    cout << "\nExchange rate: 1 USD = Rs " << RATE << endl;
    cout << "Total in INR: ";
    addINR(r, d).display();
    cout << "Total in USD: ";
    addUSD(r, d).display();
    return 0;
}
