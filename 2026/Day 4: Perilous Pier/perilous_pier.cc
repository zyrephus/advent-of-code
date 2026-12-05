#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <unordered_set>
#include <algorithm>

using namespace std;

vector<string> get_barcodes(const string& input_path) {
    vector<string> barcodes;

    ifstream file(input_path);
    string line;

    while (getline(file, line)) {
        barcodes.push_back(line);
    }

    return barcodes;
}

// Part 1
int minimum_required_instructions(const vector<string>& barcodes) {
    int total_instructions = 0;

    for (const string& barcode : barcodes) {
        unordered_set<char> unique_letters;
        for (const char& letter : barcode) {
            if (letter != '?') unique_letters.insert(letter);
        }

        int instructions = max(1, static_cast<int>(unique_letters.size()));

        // Try instruction sequence lengths from smallest to largest
        for (int i = instructions; i <= barcode.size(); ++i) {
            vector<char> letters(i, '?');
            bool valid = true;

            // Check if sequence length is a valid sequence
            for (int j = 0; j < barcode.size(); ++j) {
                if (barcode[j] == '?') continue;

                int group = j % i;

                if (letters[group] == '?') {
                    letters[group] = barcode[j];
                } else if (letters[group] != barcode[j]) {
                    valid = false;
                    break;
                }
            }

            if (valid) {
                instructions = i;
                break;
            }
        }

        total_instructions += instructions;
    }

    return total_instructions;
}

// Part 2
string combine_barcodes(const vector<string>& barcodes) {
    string combined;
    for (const string& barcode : barcodes) {
        combined += barcode;
    }

    return combined;
}

int main() {
    vector<string> barcodes = get_barcodes("input.txt");

    int instructions = minimum_required_instructions(barcodes);
    cout << instructions << endl;

    string combined = combine_barcodes(barcodes);
    int combined_instructions = minimum_required_instructions({combined});
    cout << combined_instructions << endl;

    return 0;
}
