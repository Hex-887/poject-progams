#include <iostream>
using namespace std;

int main() {
    double x, y;
    cout << "Введите x: ";
    cin >> x;
    cout << "Введите y: ";
    cin >> y;
    bool inArea = (x >= -7) && (x <= 0) &&
                  (y >= -2) && (y <= 0);
    cout << (inArea ? "TRUE" : "FALSE") << endl;
    return 0;
}
