#include <iostream>

using namespace std;

int main() {
    int k;
    cout << "Введите число K: ";
    cin >> k;

    int num;
    int count = 0;

    cout << "Вводите целые числа (0 для завершения):\n";
    cin >> num;

    while (num != 0) {
        if (num < k) {
            count++;
        }
        cin >> num;
    }

    cout << "Количество чисел, меньших " << k << ": " << count << "\n";

    return 0;
}
