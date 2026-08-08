// matrix.h at lib/

#ifndef LIB_MATRIX_H
#define LIB_MATRIX_H 1

#include <vector>
#include "deflib.h"

class Matrix {
private:
    typedef std::vector<ll> RowType;
    typedef std::vector<RowType> MatrixType;
    MatrixType matrix;
    int row, col;
public:
    // Build a inentity matrix with _row rows and _row columns.
    Matrix(int _row) {
        row = _row; col = _row;
        matrix.assign(row, std::vector<ll>(row, 0));

        for (int i = 0; i < row; i++) {
            matrix[i][i] = 1;
        }
    }

    // Build a matrix with _row rows and _col columns.
    Matrix(int _row, int _col) {
        row = _row; col = _col;
        matrix.assign(row, std::vector<ll>(col, 0));
    }

    // Build a matrix with _matrix.
    Matrix(MatrixType _matrix) {
        matrix = _matrix;
        row = _matrix.size();
        col = _matrix[0].size();
    }

    // Destructor.
    ~Matrix() {
        matrix.clear();
        row = 0;
        col = 0;
    }

    // Get the number of rows and columns.
    int getRows() const { return row; }
    int getCols() const { return col; }
    
    RowType& operator[](int i) {
        return matrix[i];
    }

    const RowType& operator[](int i) const {
        return matrix[i];
    }

    Matrix operator+(Matrix &m) {
        Matrix res(row, col);
        for (int i = 0; i < row; ++i) {
            for (int j = 0; j < col; ++j) {
                res[i][j] = matrix[i][j] + m[i][j];
            }
        }
        return res;
    }

    Matrix operator+=(Matrix &m) {
        *this = *this + m;
        return *this;
    }

    Matrix operator-(Matrix &m) {
        Matrix res(row, col);
        for (int i = 0; i < row; ++i) {
            for (int j = 0; j < col; ++j) {
                res[i][j] = matrix[i][j] - m[i][j];
            }
        }
        return res;
    }

    Matrix operator-=(Matrix &m) {
        *this = *this - m;
        return *this;
    }

    Matrix operator*(Matrix &m) {
        Matrix res(row, m.col);
        for (int i = 0; i < row; ++i) {
            for (int j = 0; j < m.col; ++j) {
                for (int k = 0; k < col; ++k) {
                    res[i][j] += matrix[i][k] * m[k][j];
                }
            }
        }
        return res;
    }

    Matrix operator*=(Matrix &m) {
        *this = *this * m;
        return *this;
    }
};

#endif /* LIB_MATRIX_H */