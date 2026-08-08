// getans.h at lib/

#ifndef GETANS_H
#define GETANS_H 1

#include <cmath>
#include <vector>
#include <algorithm>
#include "deflib.h"
#include "matrix.h"

ResultTypeOfGaussJordan GaussJordan(const Matrix& aug) {
    int n = aug.getRows();
    int m = aug.getCols() - 1;

    ResultTypeOfGaussJordan result;
    result.rref.assign(n, std::vector<double>(m + 1, 0.0));

    for (int i = 0; i < n; ++i)
        for (int j = 0; j < m + 1; ++j)
            result.rref[i][j] = static_cast<double>(aug[i][j]);

    std::vector<int> pivot_cols;
    int row = 0;

    // Perform column pivot Gaussian-Jordan elimination.
    for (int col = 0; row < n && col < m; ++col) {
        // Pivoting.
        int pivot = row;
        for (int i = row + 1; i < n; ++i)
            if (std::fabs(result.rref[i][col]) > std::fabs(result.rref[pivot][col]))
                pivot = i;
        if (std::fabs(result.rref[pivot][col]) < EPS) continue;

        // Swap lines.
        if (pivot != row) std::swap(result.rref[pivot], result.rref[row]);

        // Principal Component Normalization.
        double pv = result.rref[row][col];
        for (int j = col; j < m + 1; ++j)
            result.rref[row][j] /= pv;

        // Eliminate all other rows.
        for (int i = 0; i < n; ++i) {
            if (i == row) continue;
            double fac = result.rref[i][col];
            for (int j = col; j < m + 1; ++j)
                result.rref[i][j] -= result.rref[row][j] * fac;
        }

        // Record the pivot column.
        pivot_cols.push_back(col);
        row++;
    }

    result.rank = pivot_cols.size();

    // Check for contradictory rows
    result.has_contradiction = false;
    for (int i = row; i < n; ++i) {
        bool all_zero = true;
        for (int j = 0; j < m; ++j) {
            if (std::fabs(result.rref[i][j]) > EPS) {
                all_zero = false;
                break;
            }
        }

        if (all_zero && std::fabs(result.rref[i][m]) > EPS) {
            result.has_contradiction = true;
            break;
        }
    }

    return result;
}

int getCountOfUnknowns(const ResultTypeOfGaussJordan& res) {
    return res.rref.empty() ? 0 : (int)res.rref[0].size() - 1;
}

bool canSolve(const ResultTypeOfGaussJordan& res) {
    if (res.has_contradiction) return false;
    return (res.rank == getCountOfUnknowns(res));
}

std::vector<double> solveEquation(const ResultTypeOfGaussJordan& res) {
    int m = getCountOfUnknowns(res);
    std::vector<double> result(m);

    for (int i = 0; i < m; ++i) {
        for (size_t r = 0; r < res.rref.size(); ++r) {
            if (std::fabs(res.rref[r][i] - 1.0) < EPS) {
                result[i] = res.rref[r][m];
                break;
            }
        }
    }
    return result;
}

#endif /* GETANS_H */