#include <iostream>
#include <string>
using namespace std;

class Account {
    string name;
    double balance;
public:
    Account(string n, double b) {
        name = n;
        balance = b;
    }
    void display() {
        cout << name << ": Rs " << balance << endl;
    }
    friend void transfer(Account &from, Account &to, double amt);
};

void transfer(Account &from, Account &to, double amt) {
    if (amt > from.balance) {
        cout << "Transfer failed: insufficient balance in " << from.name << "'s account" << endl;
        return;
    }
    from.balance -= amt;
    to.balance += amt;
    cout << "Transferred Rs " << amt << " from " << from.name << " to " << to.name << endl;
}

int main() {
    string n1, n2;
    double b1, b2, amt;
    cout << "Enter name and balance of account 1: ";
    cin >> n1 >> b1;
    cout << "Enter name and balance of account 2: ";
    cin >> n2 >> b2;
    Account a1(n1, b1), a2(n2, b2);
    cout << "\nBefore transfer" << endl;
    a1.display();
    a2.display();
    cout << "\nEnter amount to transfer from " << n1 << " to " << n2 << ": ";
    cin >> amt;
    transfer(a1, a2, amt);
    cout << "\nAfter transfer" << endl;
    a1.display();
    a2.display();
    return 0;
}
