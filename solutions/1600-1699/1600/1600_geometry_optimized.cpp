#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <string>
#include <utility>
#include <vector>

constexpr int dimensions = 3;
constexpr int components = 2 * dimensions;
constexpr int decimal_base = 10;
constexpr double rounding_margin = 64 * std::numeric_limits<double>::epsilon();
using Real = __float128;
constexpr Real precise_margin = 1e-31L;

constexpr int cent_scale = 100;
constexpr std::int64_t cent_limit = std::int64_t{1} << 40;

constexpr int input_capacity = 4096;
unsigned char input_data[input_capacity];
int input_position = 0, input_available = 0;
int input_byte() {
    if (input_position == input_available) {
        input_available = static_cast<int>(std::fread(input_data, 1, input_capacity, stdin));
        input_position = 0;
        if (input_available == 0)
            return EOF;
    }
    return input_data[input_position++];
}
bool next_token(std::string &token) {
    int ch = input_byte();
    while (ch != EOF && ch <= ' ')
        ch = input_byte();
    if (ch == EOF)
        return false;
    token.clear();
    while (ch > ' ') {
        token.push_back(static_cast<char>(ch));
        ch = input_byte();
    }
    return true;
}

namespace exact {
constexpr int limb_digits = 9;
constexpr std::uint32_t limb_base = 1000000000;

struct Integer {
    std::vector<std::uint32_t> digits;
    int sign = 0;

    void normalize(int direction) {
        while (!digits.empty() && digits.back() == 0) {
            digits.pop_back();
        }
        sign = digits.empty() ? 0 : direction;
    }
};

int compare_magnitudes(const Integer &a, const Integer &b) {
    if (a.digits.size() != b.digits.size()) {
        return a.digits.size() < b.digits.size() ? -1 : 1;
    }
    for (std::size_t i = a.digits.size(); i-- > 0;) {
        if (a.digits[i] != b.digits[i]) {
            return a.digits[i] < b.digits[i] ? -1 : 1;
        }
    }
    return 0;
}

Integer operator+(const Integer &a, const Integer &b) {
    if (a.sign == 0 || b.sign == 0) {
        return a.sign == 0 ? b : a;
    }
    Integer result;
    if (a.sign == b.sign) {
        const std::size_t length = std::max(a.digits.size(), b.digits.size());
        result.digits.resize(length + 1);
        std::uint32_t carry = 0;
        for (std::size_t i = 0; i < length; ++i) {
            const std::uint32_t left = i < a.digits.size() ? a.digits[i] : 0;
            const std::uint32_t right = i < b.digits.size() ? b.digits[i] : 0;
            const std::uint32_t sum = left + right + carry;
            result.digits[i] = sum % limb_base;
            carry = sum / limb_base;
        }
        result.digits[length] = carry;
        result.normalize(a.sign);
        return result;
    }
    const bool left_larger = compare_magnitudes(a, b) >= 0;
    const auto &high = left_larger ? a : b;
    const auto &low = left_larger ? b : a;
    result.digits.resize(high.digits.size());
    std::int64_t borrow = 0;
    for (std::size_t i = 0; i < high.digits.size(); ++i) {
        const std::int64_t right = i < low.digits.size() ? low.digits[i] : 0;
        const std::int64_t difference = std::int64_t(high.digits[i]) - right - borrow;
        borrow = difference < 0;
        result.digits[i] = difference + borrow * limb_base;
    }
    result.normalize(high.sign);
    return result;
}

Integer operator-(const Integer &a, Integer b) {
    b.sign = -b.sign;
    return a + b;
}

Integer operator*(const Integer &a, const Integer &b) {
    if (a.sign == 0 || b.sign == 0) {
        return {};
    }
    Integer result;
    result.digits.resize(a.digits.size() + b.digits.size());
    for (std::size_t i = 0; i < a.digits.size(); ++i) {
        std::uint64_t carry = 0;
        for (std::size_t j = 0; j < b.digits.size(); ++j) {
            const std::uint64_t sum =
                std::uint64_t(a.digits[i]) * b.digits[j] + result.digits[i + j] + carry;
            result.digits[i + j] = sum % limb_base;
            carry = sum / limb_base;
        }
        result.digits[i + b.digits.size()] = carry;
    }
    result.normalize(a.sign * b.sign);
    return result;
}

struct Decimal {
    std::string digits;
    int exponent;
    int sign;
};

Decimal parse(const std::string &token) {
    const int sign = token.front() == '-' ? -1 : 1;
    const std::size_t start = token.front() == '-' || token.front() == '+' ? 1 : 0;
    const std::size_t marker = token.find_first_of("eE");
    const std::size_t end = std::min(marker, token.size());
    int exponent = marker == std::string::npos ? 0 : std::stoi(token.substr(marker + 1));
    std::string digits;
    bool fractional = false;
    for (std::size_t i = start; i < end; ++i) {
        if (token[i] == '.') {
            fractional = true;
        } else {
            digits.push_back(token[i]);
            exponent -= fractional;
        }
    }
    const auto first = digits.find_first_not_of('0');
    if (first == std::string::npos) {
        return {{}, 0, 0};
    }
    const auto last = digits.find_last_not_of('0');
    exponent += static_cast<int>(digits.size() - last - 1);
    return {digits.substr(first, last - first + 1), exponent, sign};
}

Integer scale(Decimal number, int exponent) {
    if (number.sign == 0) {
        return {};
    }
    number.digits.append(number.exponent - exponent, '0');
    Integer result;
    for (std::size_t end = number.digits.size(); end > 0;) {
        const std::size_t first = end > limb_digits ? end - limb_digits : 0;
        std::uint32_t digit = 0;
        for (std::size_t i = first; i < end; ++i) {
            digit = decimal_base * digit + (number.digits[i] - '0');
        }
        result.digits.push_back(digit);
        end = first;
    }
    result.sign = number.sign;
    return result;
}

// Exact signs, root ordering and output rounding use every limb.
constexpr std::uint32_t milliseconds = 1000;

Integer natural(std::uint32_t value) { return value == 0 ? Integer{} : Integer{{value}, 1}; }

Integer half(Integer value) {
    std::uint64_t carry = 0;
    for (std::size_t i = value.digits.size(); i-- > 0;) {
        const std::uint64_t digit = carry * limb_base + value.digits[i];
        value.digits[i] = digit / 2;
        carry = digit % 2;
    }
    value.normalize(1);
    return value;
}

struct Root {
    Integer a, b, c;
};

int compare_rational(const Root &root, const Integer &numerator, const Integer &denominator) {
    if (numerator.sign < 0)
        return 1;
    const Integer vertex = root.a * numerator + root.b * denominator;
    if (vertex.sign >= 0) {
        const Integer discriminant = root.b * root.b - root.a * root.c;
        return vertex.sign == 0 && discriminant.sign == 0 ? 0 : -1;
    }
    return ((root.a * numerator + (root.b + root.b) * denominator) * numerator +
            root.c * denominator * denominator)
        .sign;
}

int compare_roots(const Root &left, const Root &right) {
    if (compare_rational(right, Integer{} - left.b, left.a) > 0)
        return -1;
    Integer slope = left.b * right.a - left.a * right.b;
    slope = slope + slope;
    const Integer intercept = left.c * right.a - left.a * right.c;
    if (slope.sign == 0)
        return intercept.sign;
    return slope.sign > 0 ? compare_rational(right, Integer{} - intercept, slope)
                          : -compare_rational(right, intercept, Integer{} - slope);
}

Integer floor_time(const Root &root, std::uint32_t scale) {
    const Integer one = natural(1), denominator = natural(scale);
    Integer low, high = one;
    while (compare_rational(root, high, denominator) >= 0) {
        low = high;
        high = high + high;
    }
    while (compare_magnitudes(high - low, one) > 0) {
        const Integer middle = half(low + high);
        if (compare_rational(root, middle, denominator) >= 0)
            low = middle;
        else
            high = middle;
    }
    return low;
}

std::string time_text(const Root &root) {
    // Exact half-up rounding at a half millisecond, including enormous times.
    const Integer value = half(floor_time(root, 2 * milliseconds) + natural(1));
    std::string text = value.sign == 0 ? "0" : std::to_string(value.digits.back());
    for (std::size_t i = value.digits.size(); i > 1;) {
        const std::string chunk = std::to_string(value.digits[--i - 1]);
        text.append(limb_digits - chunk.size(), '0');
        text += chunk;
    }
    if (text.size() < 4)
        text.insert(0, 4 - text.size(), '0');
    text.insert(text.size() - 3, ".");
    return text;
}

Root coefficients(const std::array<Integer, components> &a,
                  const std::array<Integer, components> &b, const Integer &limit) {
    Root root;
    root.c = Integer{} - limit;
    for (int k = 0; k < dimensions; ++k) {
        const Integer p = b[k] - a[k];
        const Integer v = b[k + dimensions] - a[k + dimensions];
        root.c = root.c + p * p;
        root.b = root.b + p * v;
        root.a = root.a + v * v;
    }
    return root;
}
} // namespace exact

std::string normalized_token(const exact::Decimal &value) {
    if (value.sign == 0)
        return "0";
    return (value.sign < 0 ? "-" : "") + value.digits + "e" + std::to_string(value.exponent);
}

struct Object {
    std::array<Real, components> values;
    std::array<double, components> fast{};
    double position_scale = 0, velocity_scale = 0;
    std::array<std::int64_t, components> cents{};
    bool cent_grid = true;
};

void cache_cent(Object &object, int index, const char *token) {
    if (!object.cent_grid)
        return;
    const Real value = object.values[index], scaled = value * cent_scale;
    if (!(scaled >= -cent_limit && scaled <= cent_limit) || (value == 0 && token[0] == '-')) {
        object.cent_grid = false;
        return;
    }
    const auto integer = static_cast<std::int64_t>(static_cast<double>(scaled));
    object.cents[index] = integer;
    object.cent_grid &= value == static_cast<Real>(integer) / cent_scale;
}

// Parse the decimal digits before rounding to double precision for the fast path.
Real read_decimal(const char *token) {
    const bool negative = *token == '-';
    if (*token == '-' || *token == '+') {
        ++token;
    }
    Real mantissa = 0;
    int fractional = 0;
    bool after_point = false;
    while (*token != '\0' && *token != 'e' && *token != 'E') {
        if (*token == '.') {
            after_point = true;
        } else {
            mantissa = mantissa * decimal_base + (*token - '0');
            fractional += after_point;
        }
        ++token;
    }
    int exponent = (*token == '\0' ? 0 : std::atoi(token + 1)) - fractional;
    const bool divide = exponent < 0;
    Real scale = 1;
    for (Real power = decimal_base; exponent != 0; exponent /= 2) {
        if (exponent % 2 != 0) {
            scale *= power;
        }
        if (exponent / 2 != 0) {
            power *= power;
        }
    }
    const Real value = divide ? mantissa / scale : mantissa * scale;
    return negative ? -value : value;
}

template <typename T>
T dot(const std::array<T, dimensions> &a, const std::array<T, dimensions> &b) {
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
}

template <typename T>
T perpendicular_loss(const std::array<T, dimensions> &p, const std::array<T, dimensions> &v) {
    std::array<T, dimensions> cross{p[1] * v[2] - p[2] * v[1], p[2] * v[0] - p[0] * v[2],
                                    p[0] * v[1] - p[1] * v[0]};
    return dot(cross, cross);
}

bool not_approaching(const Object &a, const Object &b) {
    // Certified cents have magnitude at most two to the fortieth power.
    // Their differences and three-product sum fit signed 128-bit arithmetic.
    __int128 projection = 0;
    for (int i = 0; i < dimensions; ++i) {
        const auto position = b.cents[i] - a.cents[i];
        const auto velocity = b.cents[i + dimensions] - a.cents[i + dimensions];
        projection += static_cast<__int128>(position) * velocity;
    }
    return projection > 0;
}

double arrival(const Object &a, const Object &b, Real limit, double fast_limit) {
    std::array<Real, dimensions> position, velocity;
    std::array<double, dimensions> p, v;
    const bool cent_pair = a.cent_grid && b.cent_grid;
    if (cent_pair && not_approaching(a, b)) {
        // Starting outside the critical radius, squared distance never decreases.
        return std::numeric_limits<double>::infinity();
    }
    if (cent_pair) {
        // Bounded canonical cents give the same rounded double differences.
        // Ambiguous geometry still uses the original Real values below.
        for (int i = 0; i < dimensions; ++i) {
            p[i] = static_cast<double>(b.cents[i] - a.cents[i]) / cent_scale;
            v[i] =
                static_cast<double>(b.cents[i + dimensions] - a.cents[i + dimensions]) / cent_scale;
        }
    } else {
        for (int i = 0; i < dimensions; ++i) {
            position[i] = b.values[i] - a.values[i];
            velocity[i] = b.values[i + dimensions] - a.values[i + dimensions];
            p[i] = static_cast<double>(position[i]);
            v[i] = static_cast<double>(velocity[i]);
        }
    }
    const double infinity = std::numeric_limits<double>::infinity();
    const double length = dot(p, p), speed = dot(v, v);
    const double projection = dot(p, v);
    const double target = fast_limit * speed;
    const double loss = perpendicular_loss(p, v);
    const double discriminant = target - loss;
    const double gap = length - fast_limit;
    const double scale = length * speed;
    if (projection > rounding_margin * std::sqrt(scale) || speed == 0) {
        return infinity;
    }
    if (projection < -rounding_margin * std::sqrt(scale) &&
        std::abs(discriminant) > rounding_margin * (target + loss + scale) &&
        gap > rounding_margin * (length + fast_limit)) {
        return discriminant < 0 ? infinity : gap / (std::sqrt(discriminant) - projection);
    }
    if (cent_pair) {
        for (int i = 0; i < dimensions; ++i) {
            position[i] = b.values[i] - a.values[i];
            velocity[i] = b.values[i + dimensions] - a.values[i + dimensions];
        }
    }
    const Real precise_projection = dot(position, velocity);
    if (precise_projection >= 0) {
        return infinity;
    }
    // The cross product gives the squared separation at closest approach.
    const Real precise_target = limit * dot(velocity, velocity);
    const Real precise_loss = perpendicular_loss(position, velocity);
    const Real precise_discriminant = precise_target - precise_loss;
    if (precise_discriminant < -precise_margin * (precise_target + precise_loss)) {
        return infinity;
    }
    const long double root =
        precise_discriminant > 0 ? std::sqrt(static_cast<long double>(precise_discriminant)) : 0;
    return static_cast<double>(dot(position, position) - limit) /
           static_cast<double>(root - precise_projection);
}

// Conservative error bounds include input rounding and subnormal underflow.
// Only certified misses are discarded; every remaining root stays exact.
bool possible_collision(const Object &a, const Object &b, double limit, double deadline) {
    double projection = 0, speed = 0, length = 0;
    std::array<double, dimensions> position{}, velocity{};
    for (int k = 0; k < dimensions; ++k) {
        const double p = b.fast[k] - a.fast[k];
        const double v = b.fast[k + dimensions] - a.fast[k + dimensions];
        position[k] = p;
        velocity[k] = v;
        projection += p * v;
        speed += v * v;
        length += p * p;
    }
    const double position_scale = a.position_scale + b.position_scale;
    const double velocity_scale = a.velocity_scale + b.velocity_scale;
    const double product_scale = position_scale * velocity_scale;
    constexpr double underflow_margin = 1e-280;
    constexpr double error_factor = 512 * std::numeric_limits<double>::epsilon();
    if (projection > error_factor * product_scale + underflow_margin)
        return false;
    const double discriminant = projection * projection - speed * (length - limit);
    const double error = error_factor * (product_scale * product_scale +
                                         speed * (position_scale * position_scale + limit)) +
                         underflow_margin;
    if (discriminant < -error)
        return false;
    if (std::isfinite(deadline)) {
        double future_projection = 0, future_length = 0;
        for (int k = 0; k < dimensions; ++k) {
            const double p = position[k] + velocity[k] * deadline;
            future_projection += p * velocity[k];
            future_length += p * p;
        }
        const double future_scale = position_scale + velocity_scale * deadline;
        const double projection_error =
            error_factor * future_scale * velocity_scale + underflow_margin;
        const double gap_error =
            error_factor * (future_scale * future_scale + limit) + underflow_margin;
        // Still outside and approaching at an upper bound on the best entry:
        // this pair cannot be the first collision.
        if (future_projection < -projection_error && future_length - limit > gap_error)
            return false;
    }
    return true;
}

double time_upper_bound(const exact::Root &root) {
    const auto ticks = exact::floor_time(root, exact::milliseconds);
    if (ticks.digits.size() > 2)
        return std::numeric_limits<double>::infinity();
    std::uint64_t value = 0;
    for (std::size_t i = ticks.digits.size(); i-- > 0;)
        value = value * exact::limb_base + ticks.digits[i];
    if (value > (std::uint64_t{1} << 52))
        return std::numeric_limits<double>::infinity();
    // The integer is exactly representable; nextafter rounds division upward.
    return std::nextafter((static_cast<double>(value) + 1) / exact::milliseconds,
                          std::numeric_limits<double>::infinity());
}

int main() {
    std::string token;
    if (!next_token(token))
        return 0;
    const int count = std::stoi(token);
    if (!next_token(token))
        return 0;
    const exact::Decimal distance_decimal = exact::parse(token);
    const bool cent_radius = distance_decimal.exponent >= -2;
    const std::string distance_token = normalized_token(distance_decimal);
    const Real distance = cent_radius ? read_decimal(distance_token.c_str()) : 0;
    const Real limit = distance * distance;
    const double fast_distance = std::strtod(distance_token.c_str(), nullptr);
    const double fast_limit = fast_distance * fast_distance;
    int exponent = distance_decimal.exponent;
    bool exact_needed = !cent_radius;
    std::vector<Object> objects(count);
    std::vector<std::array<exact::Decimal, components>> decimals(count);
    for (int object = 0; object < count; ++object) {
        for (int i = 0; i < components; ++i) {
            if (!next_token(token))
                return 0;
            auto &value = decimals[object][i];
            value = exact::parse(token);
            objects[object].fast[i] = std::strtod(token.c_str(), nullptr);
            if (i < dimensions)
                objects[object].position_scale += std::abs(objects[object].fast[i]);
            else
                objects[object].velocity_scale += std::abs(objects[object].fast[i]);
            if (value.sign != 0)
                exponent = std::min(exponent, value.exponent);
            // Only exactly normalized cents may enter the fixed-precision fast path.
            if (value.exponent < -2) {
                objects[object].cent_grid = false;
                exact_needed = true;
                continue;
            }
            const std::string normalized = normalized_token(value);
            objects[object].values[i] = read_decimal(normalized.c_str());
            cache_cent(objects[object], i, token.c_str());
        }
        exact_needed |= !objects[object].cent_grid;
    }
    std::vector<std::array<exact::Integer, components>> exact_objects;
    exact::Integer exact_limit;
    const auto prepare_exact = [&]() {
        if (!exact_objects.empty())
            return;
        // Reuse teaching arithmetic for non-cent pairs and exact candidate ordering.
        exact_objects.resize(count);
        for (int i = 0; i < count; ++i)
            for (int k = 0; k < components; ++k)
                exact_objects[i][k] = exact::scale(decimals[i][k], exponent);
        const exact::Integer radius = exact::scale(distance_decimal, exponent);
        exact_limit = radius * radius;
    };
    if (exact_needed)
        prepare_exact();
    exact::Root earliest;
    double deadline = std::numeric_limits<double>::infinity();
    int first = 0, second = 0;
    for (int i = 0; i < count; ++i) {
        for (int j = i + 1; j < count; ++j) {
            const bool precise = !cent_radius || !objects[i].cent_grid || !objects[j].cent_grid;
            if (!possible_collision(objects[i], objects[j], fast_limit, deadline))
                continue;
            if (!precise && !std::isfinite(arrival(objects[i], objects[j], limit, fast_limit)))
                continue;
            prepare_exact();
            auto candidate = exact::coefficients(exact_objects[i], exact_objects[j], exact_limit);
            if (candidate.b.sign >= 0 ||
                (candidate.b * candidate.b - candidate.a * candidate.c).sign < 0)
                continue;
            if (first == 0 || exact::compare_roots(candidate, earliest) < 0) {
                earliest = std::move(candidate);
                deadline = time_upper_bound(earliest);
                first = i + 1;
                second = j + 1;
            }
        }
    }
    if (first == 0)
        std::puts("OK");
    else
        std::printf("ALARM!\n%s %d %d\n", exact::time_text(earliest).c_str(), first, second);
}
