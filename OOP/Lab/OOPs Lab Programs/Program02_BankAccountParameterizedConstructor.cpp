#include <iostream>
#include <string>
using namespace std;

class BankAccount {
    string name;
    long accNo;
    double balance;
public:
    BankAccount(string n, long a, double b) {
        name = n;
        accNo = a;
        balance = b;
    }
    void deposit(double amt) {
        balance += amt;
        cout << "Deposited " << amt << ". Balance: " << balance << endl;
    }
    void withdraw(double amt) {
        if (amt > balance)
            cout << "Insufficient balance" << endl;
        else {
            balance -= amt;
            cout << "Withdrawn " << amt << ". Balance: " << balance << endl;
        }
    }
    void display() {
        cout << "\nName: " << name << "\nAccount No: " << accNo << "\nBalance: " << balance << endl;
    }
};

int main() {
    string name;
    long accNo;
    double bal, amt;
    cout << "Enter name: ";
    getline(cin, name);
    cout << "Enter account number: ";
    cin >> accNo;
    cout << "Enter initial balance: ";
    cin >> bal;
    BankAccount acc(name, accNo, bal);
    cout << "Enter amount to deposit: ";
    cin >> amt;
    acc.deposit(amt);
    cout << "Enter amount to withdraw: ";
    cin >> amt;
    acc.withdraw(amt);
    acc.display();
    return 0;
}
