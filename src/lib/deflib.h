// deflib.h at lib/

#ifndef LIB_DEFLIB_H
#define LIB_DEFLIB_H 1

#include <vector>

typedef long long ll;

// Single input type.
struct SingleInputType {
    int number_of_unknowns;
    std::vector<ll> coefficients;
    ll result;
};

// Multiple input type.
struct MultipleInputType {
    int number_of_unknowns;
    int number_of_equations;
    std::vector<std::vector<ll>> coefficients;
    std::vector<ll> results;
};

typedef SingleInputType Equation;
typedef MultipleInputType EquationSystem;

const double EPS = 1e-12;

// Result type of Gauss-Jordan (at getans.h).
struct ResultTypeOfGaussJordan{
    std::vector<std::vector<double>> rref;
    int rank;
    bool has_contradiction;
};

#endif /* LIB_DEFLIB_H */