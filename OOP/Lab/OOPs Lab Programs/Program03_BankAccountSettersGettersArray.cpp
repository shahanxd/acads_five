#include <iostream>
#include <string>
using namespace std;

class BankAccount {
    string name;
    long accNo;
    double balance;
public:
    void setName(string n) { name = n; }
    void setAccNo(long a) { accNo = a; }
    void setBalance(double b) { balance = b; }
    string getName() { return name; }
    long getAccNo() { return accNo; }
    double getBalance() { return balance; }
};

int main() {
    int n;
    cout << "Enter number of accounts: ";
    cin >> n;
    BankAccount acc[50];
    for (int i = 0; i < n; i++) {
        string name;
        long a;
        double b;
        cout << "\nAccount " << i + 1 << endl;
        cout << "Enter name: ";
        getline(cin >> ws, name);
        cout << "Enter account number: ";
        cin >> a;
        cout << "Enter balance: ";
        cin >> b;
        acc[i].setName(name);
        acc[i].setAccNo(a);
        acc[i].setBalance(b);
    }
    cout << "\nName\tAccount No\tBalance" << endl;
    for (int i = 0; i < n; i++)
        cout << acc[i].getName() << "\t" << acc[i].getAccNo() << "\t\t" << acc[i].getBalance() << endl;
    int maxIdx = 0;
    for (int i = 1; i < n; i++)
        if (acc[i].getBalance() > acc[maxIdx].getBalance())
            maxIdx = i;
    cout << "\nHighest balance: " << acc[maxIdx].getName() << " (" << acc[maxIdx].getBalance() << ")" << endl;
    return 0;
}
