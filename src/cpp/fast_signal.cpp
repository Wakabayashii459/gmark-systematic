#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <vector>
#include <cmath>

namespace py = pybind11;

std::vector<double> fast_diff(const std::vector<double>& x) {
    std::vector<double> out(x.size());
    out[0] = 0.0;
    for (size_t i = 1; i < x.size(); ++i) {
        out[i] = x[i] - x[i-1];
    }
    return out;
}

PYBIND11_MODULE(fast_signal, m) {
    m.def("fast_diff", &fast_diff, "Fast difference operator");
}
