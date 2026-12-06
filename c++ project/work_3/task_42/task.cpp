#include <iostream>

using namespace std;

int main() {
    int n;
    cout << "Введите количество слагаемых n: ";
    cin >> n;

    int sum = 0;
    int current = 1; // Первое нечётное слагаемое

    for (int i = 0; i < n; ++i) {
        sum += current;
        current += 2; // Переходим к следующему нечётному числу
    }

    cout << "Сумма S = " << sum << "\n";

    return 0;
}
