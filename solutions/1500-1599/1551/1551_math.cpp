#include <algorithm>
#include <iostream>
#include <map>
#include <string>
using namespace std;

int main() {
    int n;
    cin >> n;
    map<string, int> count;
    int largest = 0;
    for (int i = 0; i < 1 << n; i++) {
        string name, prefecture;
        cin >> name >> prefecture;
        largest = max(largest, ++count[prefecture]);
    }
    // Let k = ceil(log2 c) for the largest prefecture; at least k rounds are unsafe.
    // Deal prefecture-sorted wrestlers into 2^k equal bracket blocks.
    // Each block has distinct prefectures, so its first n-k rounds are safe.
    int unsafe = 0;
    while (1 << unsafe < largest)
        unsafe++;
    cout << n - unsafe << "\n";
}
