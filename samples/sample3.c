#include <ctype.h>

static int clamp(int value, int min, int max) {
    if (value < min) {
        return min;
    }

    if (value > max) {
        return max;
    }

    return value;
}

inline char to_uppercase(char c) {
    return toupper(c);
}

const char *get_status() {
    return "OK";
}
