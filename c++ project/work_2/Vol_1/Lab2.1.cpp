#include <iostream>
using namespace std;

int main() {
    double x, y;
    cout << "Введите x: ";
    cin >> x;
    cout << "Введите y: ";
    cin >> y;

    // Условие принадлежности фигуре из табл. 4 (вариант 2)
    if ((x >= -2) && (x <= 2) && (y >= 0) && (y <= 4)) {
        cout << "Точка принадлежит области" << endl;
    } else {
        cout << "Точка не принадлежит области" << endl;
    }

    return 0;
}
