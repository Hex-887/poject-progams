#include <iostream>
#include <cmath>

using namespace std;

int main() {
    int n;
    cout << "Введите количество чисел n: ";
    cin >> n;

    double product = 1.0; // Используем double, чтобы избежать переполнения

    cout << "Введите " << n << " чисел:\n";
    for (int i = 0; i < n; ++i) {
        double num;
        cin >> num;
        product *= num;
    }

    // Проверка на возможность извлечения корня чётной степени из отрицательного числа
    if (product < 0 && n % 2 == 0) {
        cout << "Невозможно вычислить среднее геометрическое (отрицательное произведение при чётном n).\n";
    } else if (product < 0) {
        double geomMean = -pow(-product, 1.0 / n);
        cout << "Среднее геометрическое: " << geomMean << "\n";
    } else {
        double geomMean = pow(product, 1.0 / n);
        cout << "Среднее геометрическое: " << geomMean << "\n";
    }

    return 0;
}
