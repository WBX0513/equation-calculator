// dll_export.cpp at lib/

#include <vector>
#include "deflib.h"
#include "getans.h"
#include "matrix.h"
#include "input_to_matrix.h"

// dll_export.cpp at lib/

#include <vector>
#include "deflib.h"
#include "getans.h"
#include "matrix.h"
#include "input_to_matrix.h"

#ifdef _WIN32
    #define EXPORT __declspec(dllexport)
#else
    #define EXPORT __attribute__((visibility("default")))
#endif

extern "C" {
    EXPORT int solve_linear(
        const double* A_flat,
        int m,
        int n,
        const double* b,
        double* result
    ) {
        if (m <= 0 || n <= 0 || A_flat == nullptr || b == nullptr || result == nullptr)
            return -2;

        Matrix aug(m, n + 1);
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                aug[i][j] = static_cast<ll>(A_flat[i * n + j]);
            }
            aug[i][n] = static_cast<ll>(b[i]);
        }

        ResultTypeOfGaussJordan res = GaussJordan(aug);

        if (!canSolve(res))
            return -1;

        std::vector<double> sol = solveEquation(res);
        for (int i = 0; i < n; ++i) {
            result[i] = sol[i];
        }
        return 0;
    }
}