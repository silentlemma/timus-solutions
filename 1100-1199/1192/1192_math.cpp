#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using u32 = std::uint32_t;
using u64 = std::uint64_t;
using i64 = std::int64_t;
constexpr u64 LIMB_BASE = 1000000000;
constexpr std::size_t LIMB_DIGITS = 9, INITIAL_DIGITS = 32;
constexpr u64 DECIMAL = 10, GRAVITY = 10, CENTS = 100;
constexpr std::size_t MINIMUM_DIGITS = 3;
constexpr u64 TAYLOR_ODD_START = 3;
constexpr u64 PI_NUMERATOR = 31415926535ULL; // the statement's pi, scaled by 10^10
constexpr u64 ANGLE_DENOMINATOR = 900000000000ULL;

// Nonnegative integers in little-endian base-10^9 limbs; zero has no limbs.
struct Nat {
    std::vector<u32> words;

    explicit Nat(u64 value = 0) {
        while (value != 0) {
            words.push_back(u32(value % LIMB_BASE));
            value /= LIMB_BASE;
        }
    }
    void normalize() {
        while (!words.empty() && words.back() == 0)
            words.pop_back();
    }
    static Nat decimal(const std::string &text) {
        Nat result;
        for (std::size_t end = text.size(); end != 0;) {
            const std::size_t begin = end > LIMB_DIGITS ? end - LIMB_DIGITS : 0;
            u32 value = 0;
            for (std::size_t i = begin; i < end; ++i) {
                assert(text[i] >= '0' && text[i] <= '9');
                value = value * u32(DECIMAL) + u32(text[i] - '0');
            }
            result.words.push_back(value);
            end = begin;
        }
        result.normalize();
        return result;
    }
    static Nat powerOfTen(std::size_t exponent) {
        Nat result;
        result.words.assign(exponent / LIMB_DIGITS, 0);
        u32 value = 1;
        for (std::size_t i = 0; i < exponent % LIMB_DIGITS; ++i)
            value *= u32(DECIMAL);
        result.words.push_back(value);
        return result;
    }
    int compare(const Nat &other) const {
        if (words.size() != other.words.size())
            return words.size() < other.words.size() ? -1 : 1;
        for (std::size_t i = words.size(); i != 0; --i)
            if (words[i - 1] != other.words[i - 1])
                return words[i - 1] < other.words[i - 1] ? -1 : 1;
        return 0;
    }
    Nat add(const Nat &other) const {
        Nat result;
        u64 carry = 0;
        for (std::size_t i = 0; i < std::max(words.size(), other.words.size()); ++i) {
            u64 value = carry;
            if (i < words.size())
                value += words[i];
            if (i < other.words.size())
                value += other.words[i];
            result.words.push_back(u32(value % LIMB_BASE));
            carry = value / LIMB_BASE;
        }
        if (carry != 0)
            result.words.push_back(u32(carry));
        return result;
    }
    Nat subtract(const Nat &other) const {
        assert(compare(other) >= 0);
        Nat result;
        i64 borrow = 0;
        for (std::size_t i = 0; i < words.size(); ++i) {
            i64 value = i64(words[i]) - borrow;
            if (i < other.words.size())
                value -= other.words[i];
            if (value < 0) {
                value += i64(LIMB_BASE);
                borrow = 1;
            } else
                borrow = 0;
            result.words.push_back(u32(value));
        }
        assert(borrow == 0);
        result.normalize();
        return result;
    }
    Nat saturatingSubtract(const Nat &other) const {
        return compare(other) < 0 ? Nat() : subtract(other);
    }
    Nat timesDigit(u32 digit) const {
        Nat result;
        if (digit == 0)
            return result;
        u64 carry = 0;
        for (u32 part : words) {
            const u64 value = u64(part) * digit + carry;
            result.words.push_back(u32(value % LIMB_BASE));
            carry = value / LIMB_BASE;
        }
        if (carry != 0)
            result.words.push_back(u32(carry));
        return result;
    }
    Nat multiply(const Nat &other) const {
        Nat result;
        if (words.empty() || other.words.empty())
            return result;
        result.words.assign(words.size() + other.words.size(), 0);
        for (std::size_t i = 0; i < words.size(); ++i) {
            u64 carry = 0;
            for (std::size_t j = 0; j < other.words.size(); ++j) {
                const u64 value = result.words[i + j] + u64(words[i]) * other.words[j] + carry;
                result.words[i + j] = u32(value % LIMB_BASE);
                carry = value / LIMB_BASE;
            }
            result.words[i + other.words.size()] = u32(carry);
        }
        result.normalize();
        return result;
    }
    std::pair<Nat, Nat> divRem(const Nat &divisor) const {
        assert(!divisor.words.empty());
        if (compare(divisor) < 0)
            return {Nat(), *this};
        if (divisor.words.size() == 1) {
            Nat quotient(*this);
            u64 remainder = 0;
            for (std::size_t i = quotient.words.size(); i != 0; --i) {
                const u64 value = remainder * LIMB_BASE + quotient.words[i - 1];
                quotient.words[i - 1] = u32(value / divisor.words[0]);
                remainder = value % divisor.words[0];
            }
            quotient.normalize();
            return {quotient, Nat(remainder)};
        }
        Nat quotient, remainder;
        quotient.words.assign(words.size(), 0);
        for (std::size_t i = words.size(); i != 0; --i) {
            remainder.words.insert(remainder.words.begin(), words[i - 1]);
            remainder.normalize();
            if (remainder.compare(divisor) < 0)
                continue;
            // Previous remainder < divisor, so one quotient limb suffices
            // after appending the next base-10^9 digit.
            u32 low = 0, high = u32(LIMB_BASE - 1);
            while (low < high) {
                const u32 mid = low + (high - low + 1) / 2;
                if (divisor.timesDigit(mid).compare(remainder) <= 0)
                    low = mid;
                else
                    high = mid - 1;
            }
            quotient.words[i - 1] = low;
            if (low != 0)
                remainder = remainder.subtract(divisor.timesDigit(low));
        }
        quotient.normalize();
        return {quotient, remainder};
    }
    Nat divide(const Nat &divisor) const { return divRem(divisor).first; }
    Nat ceilDivide(const Nat &divisor) const {
        auto qr = divRem(divisor);
        return qr.second.words.empty() ? qr.first : qr.first.add(Nat(1));
    }
    std::string text() const {
        if (words.empty())
            return "0";
        std::string result = std::to_string(words.back());
        for (std::size_t i = words.size() - 1; i != 0; --i) {
            const std::string part = std::to_string(words[i - 1]);
            result += std::string(LIMB_DIGITS - part.size(), '0') + part;
        }
        return result;
    }
};

std::pair<Nat, Nat> retentionBounds(std::string token, std::size_t digits, const Nat &scale) {
    if (!token.empty() && token[0] == '+')
        token.erase(0, 1);
    const std::size_t at = token.find_first_of("eE");
    const std::string coefficient = token.substr(0, at);
    i64 exponent = 0;
    if (at != std::string::npos) {
        const std::string part = token.substr(at + 1);
        const bool negative = !part.empty() && part[0] == '-';
        std::size_t i = !part.empty() && (negative || part[0] == '+') ? 1 : 0;
        const i64 limit = i64(token.size() + digits + DECIMAL);
        for (; i < part.size(); ++i) {
            const i64 digit = part[i] - '0';
            exponent =
                exponent > (limit - digit) / i64(DECIMAL) ? limit : exponent * i64(DECIMAL) + digit;
        }
        if (negative)
            exponent = -exponent;
    }
    const std::size_t point = coefficient.find('.');
    const std::size_t integerDigits = point == std::string::npos ? coefficient.size() : point;
    std::string raw;
    for (char ch : coefficient)
        if (ch != '.')
            raw.push_back(ch);
    const std::size_t first = raw.find_first_not_of('0');
    if (first == std::string::npos)
        throw std::invalid_argument("K must exceed one");
    const std::string significant = raw.substr(first);
    const i64 power = i64(integerDigits) - i64(first) - 1 + exponent;
    if (power >= i64(digits) + 2) {
        // K >= 100*scale puts the extra scale/(K-1) strictly below one.
        return {scale, scale.add(Nat(1))};
    }
    Nat numerator = Nat::decimal(significant), denominator(1);
    const i64 shift = power - i64(significant.size()) + 1;
    if (shift >= 0)
        numerator = numerator.multiply(Nat::powerOfTen(std::size_t(shift)));
    else
        denominator = Nat::powerOfTen(std::size_t(-shift));
    if (numerator.compare(denominator) <= 0)
        throw std::invalid_argument("K must exceed one");
    const Nat loss = numerator.subtract(denominator), scaled = scale.multiply(numerator);
    return {scaled.divide(loss), scaled.ceilDivide(loss)};
}

std::pair<Nat, Nat> sineBounds(u64 angle, const Nat &scale) {
    Nat numerator(angle * PI_NUMERATOR), denominator(ANGLE_DENOMINATOR);
    const Nat scaled = scale.multiply(numerator);
    Nat termLow = scaled.divide(denominator), termHigh = scaled.ceilDivide(denominator);
    Nat positiveLow, positiveHigh, negativeLow, negativeHigh;
    numerator = numerator.multiply(numerator);
    denominator = denominator.multiply(denominator);
    for (u64 index = 0;; ++index) {
        if (index % 2 == 0) {
            positiveLow = positiveLow.add(termLow);
            positiveHigh = positiveHigh.add(termHigh);
        } else {
            negativeLow = negativeLow.add(termLow);
            negativeHigh = negativeHigh.add(termHigh);
        }
        const Nat divisor =
            denominator.multiply(Nat(2 * index + 2)).multiply(Nat(2 * index + TAYLOR_ODD_START));
        termLow = termLow.multiply(numerator).divide(divisor);
        termHigh = termHigh.multiply(numerator).ceilDivide(divisor);
        if (index >= 1 && termHigh.compare(Nat(1)) <= 0)
            break;
    }
    // The loop stops with decreasing terms and the next upper term at most one unit.
    // The remaining alternating tail is therefore bounded by one scaled unit.
    return {positiveLow.saturatingSubtract(negativeHigh).saturatingSubtract(Nat(1)),
            positiveHigh.saturatingSubtract(negativeLow).add(Nat(1))};
}

// One flight covers v^2 sin(2a) / g; every bounce keeps the angle and
// divides v^2 by K, so flights form a geometric series with ratio 1/K.
std::string distance(u64 speed, u64 angle, const std::string &retention) {
    if (speed == 0 || angle == 0)
        return "0.00";
    for (std::size_t digits = INITIAL_DIGITS;; digits *= 2) {
        const Nat scale = Nat::powerOfTen(digits);
        const auto sine = sineBounds(angle, scale),
                   factor = retentionBounds(retention, digits, scale);
        const Nat denominator = scale.multiply(scale),
                  multiplier(speed * speed * (CENTS / GRAVITY));
        const auto rounded = [&](const Nat &s, const Nat &f) {
            return s.multiply(f)
                .multiply(multiplier)
                .timesDigit(2)
                .add(denominator)
                .divide(denominator.timesDigit(2));
        };
        const Nat low = rounded(sine.first, factor.first),
                  high = rounded(sine.second, factor.second);
        if (low.compare(high) == 0) {
            std::string result = low.text();
            while (result.size() < MINIMUM_DIGITS)
                result.insert(result.begin(), '0');
            result.insert(result.size() - 2, ".");
            return result;
        }
        if (digits > std::numeric_limits<std::size_t>::max() / 2)
            throw std::length_error("precision exceeds address space");
    }
}

int main() {
    u64 speed, angle;
    std::string retention;
    if (std::cin >> speed >> angle >> retention)
        std::cout << distance(speed, angle, retention) << '\n';
}
