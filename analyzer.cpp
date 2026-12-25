#include <iostream>
#include <sstream>
#include <string>
using namespace std;

int main() {
    string text, line;

    while (getline(cin, line)) {
        if (!text.empty()) text += " ";
        text += line;
    }

    stringstream ss(text);
    string word;
    int words = 0;

    while (ss >> word) {
        words++;
    }

    cout << "Words: " << words << endl;
    cout << "Characters: " << text.length() << endl;

    return 0;
}
