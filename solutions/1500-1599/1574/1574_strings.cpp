#include <iostream>
#include <string>
using namespace std;

int main() {
    string line;
    cin >> line;
    // With zero total balance, a shift stays nonnegative exactly when
    // it starts after a prefix of minimum balance.
    int balance = 0, lowest = 0, count = 0;
    for (size_t i = 0; i < line.size(); i++) {
        balance += line[i] == '(' ? 1 : -1;
        if (i == 0 || balance < lowest)
            lowest = balance, count = 1;
        else if (balance == lowest)
            count++;
    }
    cout << (balance == 0 ? count : 0) << endl;
}
