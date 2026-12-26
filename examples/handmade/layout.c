/* Четыре варианта одного прохода. Сборка и границы измерений описаны в README.md. */
#define _POSIX_C_SOURCE 200809L
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

enum { N = 65536, SERIES = 12 };
typedef struct {
    uint32_t x, kind, spare[6];
} Row;
static Row rows[N];
static uint32_t xs[N], kinds[N], out[N], expected[N];
static volatile uint32_t witness;

static uint32_t twice(uint32_t x) { return 2u*x; }
static uint32_t next(uint32_t x) { return x+1u; }
static uint32_t (*const functions[])(uint32_t) = {twice, next};

static void rows_tag(size_t n) {
    for (size_t i = 0; i < n; ++i)
        out[i] = rows[i].kind ? next(rows[i].x) : twice(rows[i].x);
}
static void rows_call(size_t n) {
    for (size_t i = 0; i < n; ++i)
        out[i] = functions[rows[i].kind](rows[i].x);
}
static void arrays_tag(size_t n) {
    for (size_t i = 0; i < n; ++i)
        out[i] = kinds[i] ? next(xs[i]) : twice(xs[i]);
}
static void arrays_call(size_t n) {
    for (size_t i = 0; i < n; ++i)
        out[i] = functions[kinds[i]](xs[i]);
}

static uint64_t now_ns(void) {
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t) != 0) {
        perror("clock_gettime");
        exit(EXIT_FAILURE);
    }
    return (uint64_t)t.tv_sec*1000000000u + (uint64_t)t.tv_nsec;
}

int main(void) {
    void (*const passes[])(size_t) = {rows_tag, rows_call, arrays_tag, arrays_call};
    const char *labels[] = {"rows_tag", "rows_call", "arrays_tag", "arrays_call"};
    uint32_t seed = 573;
    for (size_t i = 0; i < N; ++i) {
        seed = 1664525u*seed + 1013904223u;
        uint32_t x = i == 0 ? 0 : i == 1 ? UINT32_MAX : seed;
        uint32_t kind = (seed >> 20) & 1u;
        rows[i] = (Row){x, kind, {0}};
        xs[i] = x;
        kinds[i] = kind;
        expected[i] = x + (kind ? 1u : x);
    }
    printf("records=%d row_bytes=%zu\n", N, sizeof(Row));
    for (int round = -1; round < SERIES; ++round) {
        for (int k = 0; k < 4; ++k) {
            int id = (k + round + 1) % 4;
            for (size_t i = 0; i < N; ++i) out[i] = ~expected[i];
            uint64_t start = now_ns();
            passes[id](N);
            uint64_t finish = now_ns();
            for (size_t i = 0; i < N; ++i) {
                if (expected[i] != out[i]) {
                    fprintf(stderr, "%s mismatch %zu\n", labels[id], i);
                    return EXIT_FAILURE;
                }
            }
            witness = out[(round + 1) % N];
            if (finish <= start) {
                fputs("clock resolution\n", stderr);
                return EXIT_FAILURE;
            }
            if (round >= 0)
                printf("%d %s %llu\n", round, labels[id], (unsigned long long)(finish - start));
        }
    }
    return EXIT_SUCCESS;
}
