#include <iostream>
using namespace std;

class MangoFarm {
    int trees;
    float mangoesPerTree;
    float costPerTree;
    float pricePerMango;
public:
    void getData() {
        cout << "Enter number of trees: ";
        cin >> trees;
        cout << "Enter mangoes produced per tree: ";
        cin >> mangoesPerTree;
        cout << "Enter cost of maintenance per tree: ";
        cin >> costPerTree;
        cout << "Enter selling price per mango: ";
        cin >> pricePerMango;
    }
    float production() { return trees * mangoesPerTree; }
    float sales() { return production() * pricePerMango; }
    float cost() { return trees * costPerTree; }
    float profit() { return sales() - cost(); }
    void display() {
        cout << "\nTotal Production: " << production() << " mangoes" << endl;
        cout << "Total Sales: Rs " << sales() << endl;
        cout << "Total Cost: Rs " << cost() << endl;
        if (profit() >= 0)
            cout << "Profit: Rs " << profit() << endl;
        else
            cout << "Loss: Rs " << -profit() << endl;
    }
};

int main() {
    MangoFarm m;
    m.getData();
    m.display();
    return 0;
}
