#include <iostream>
#include <cstring>
using namespace std;

class String {
    char str[100];
public:
    String() { str[0] = '\0'; }
    String(const char *s) { strcpy(str, s); }
    String operator+(String s) {
        String r;
        strcpy(r.str, str);
        strcat(r.str, s.str);
        return r;
    }
    bool operator==(String s) { return strcmp(str, s.str) == 0; }
    bool operator<(String s) { return strcmp(str, s.str) < 0; }
    bool operator>(String s) { return strcmp(str, s.str) > 0; }
    int length() { return strlen(str); }
    void display() { cout << str; }
};

int main() {
    char a[50], b[50];
    cout << "Enter first string: ";
    cin >> a;
    cout << "Enter second string: ";
    cin >> b;
    String s1(a), s2(b), s3;
    s3 = s1 + s2;
    cout << "\nConcatenated string: ";
    s3.display();
    cout << "\nLength of concatenated string: " << s3.length() << endl;
    if (s1 == s2)
        cout << "Strings are equal" << endl;
    else if (s1 < s2) {
        s1.display();
        cout << " comes before ";
        s2.display();
        cout << endl;
    } else {
        s1.display();
        cout << " comes after ";
        s2.display();
        cout << endl;
    }
    return 0;
}
