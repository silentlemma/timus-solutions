#include <cctype>
#include <cstdio>
#include <cstring>

const int MAX_QUOTA = 12, MAX_NAME_LENGTH = 36, LINE_BUFFER = 64;

int main() {
    char line[LINE_BUFFER], seen[MAX_QUOTA][MAX_NAME_LENGTH + 1];
    int year, n, quota, count = 0;
    if (scanf("%d %d %d", &year, &n, &quota) != 3)
        return 0;
    int tail;
    do {
        tail = getchar();
    } while (tail != '\n' && tail != EOF);
    for (int i = 0; i < n; i++) {
        fgets(line, LINE_BUFFER, stdin);
        char *team = line;
        team[std::strcspn(team, "\r\n")] = 0;
        // Only the space immediately before '#' belongs to the separator.
        char *separator = std::strstr(team, " #");
        char *universityEnd = separator ? separator : team + std::strlen(team);
        char university[MAX_NAME_LENGTH + 1];
        int length = universityEnd - team;
        for (int j = 0; j < length; j++)
            university[j] = std::tolower(static_cast<unsigned char>(team[j]));
        university[length] = 0;
        // Only quota universities are retained; the next unseen university
        // is the answer, so a fixed small array needs no tree allocations.
        bool duplicate = false;
        for (int j = 0; j < count; j++)
            if (std::strcmp(seen[j], university) == 0)
                duplicate = true;
        if (duplicate)
            continue;
        if (count == quota) {
            puts(team);
            return 0;
        }
        std::strcpy(seen[count++], university);
    }
}
