#include <iostream>
#include <string>
using namespace std;

class Furniture {
    string type;
    float length, width, height;
    float ratePerCubicUnit;
public:
    void getData() {
        cout << "Enter furniture type: ";
        getline(cin >> ws, type);
        cout << "Enter length, width and height: ";
        cin >> length >> width >> height;
        cout << "Enter rate per cubic unit: ";
        cin >> ratePerCubicUnit;
    }
    float area() { return 2 * (length * width + width * height + height * length); }
    float volume() { return length * width * height; }
    float price() { return volume() * ratePerCubicUnit; }
    void display() {
        cout << "\nFurniture: " << type << endl;
        cout << "Surface Area: " << area() << endl;
        cout << "Volume: " << volume() << endl;
        cout << "Price: Rs " << price() << endl;
    }
};

int main() {
    Furniture f;
    f.getData();
    f.display();
    return 0;
}
