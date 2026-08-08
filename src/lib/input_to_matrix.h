// input_to_matrix.h at lib/

#ifndef LIB_INPUT_TO_MATRIX_H
#define LIB_INPUT_TO_MATRIX_H 1

#include <vector>
#include "matrix.h"
#include "deflib.h"

Matrix inputToMatrix(const Equation& input) {
    Matrix matrix(1, input.number_of_unknowns + 1);
    for (int i = 0; i < input.number_of_unknowns; ++i) {
        matrix[0][i] = input.coefficients[i];
    }
    matrix[0][input.number_of_unknowns] = input.result;
    return matrix;
}

Matrix inputToMatrix(const EquationSystem& input) {
    Matrix matrix(input.number_of_equations, input.number_of_unknowns + 1);
    for (int i = 0; i < input.number_of_equations; ++i) {
        for (int j = 0; j < input.number_of_unknowns; ++j) {
            matrix[i][j] = input.coefficients[i][j];
        }
        matrix[i][input.number_of_unknowns] = input.results[i];
    }
    return matrix;
}

#endif /* LIB_INPUT_TO_MATRIX_H */