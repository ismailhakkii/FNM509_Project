"""
Polynomial Inverse using Extended Euclidean Algorithm.
This is the CORRECT way to find f^(-1) mod (p, x^N-1).
"""

from typing import Tuple, List, Optional


def poly_ext_gcd(a_coeffs: List[int], b_coeffs: List[int], N: int, modulus: int) -> Tuple[List[int], List[int], List[int]]:
    """
    Extended Euclidean Algorithm for polynomials in Z_modulus[x]/(x^N-1).
    
    Returns (gcd, s, t) where gcd = s*a + t*b (mod x^N-1, modulus)
    """
    # Reduce mod (x^N-1)
    def reduce_mod_xn_minus_1(coeffs):
        while len(coeffs) > N:
            # x^N = 1, so x^k = x^(k mod N)
            # Move coefficients from position >= N to position (i mod N)
            new_coeffs = coeffs[:N]
            for i in range(N, len(coeffs)):
                new_coeffs[i % N] = (new_coeffs[i % N] + coeffs[i]) % modulus
            coeffs = new_coeffs
        while len(coeffs) < N:
            coeffs.append(0)
        return [c % modulus for c in coeffs]
    
    # Polynomial multiplication mod (x^N-1, modulus)
    def poly_mul(p1, p2):
        result = [0] * (len(p1) + len(p2) - 1)
        for i, c1 in enumerate(p1):
            for j, c2 in enumerate(p2):
                result[i+j] = (result[i+j] + c1 * c2) % modulus
        return reduce_mod_xn_minus_1(result)
    
    # Polynomial subtraction
    def poly_sub(p1, p2):
        result = []
        for i in range(max(len(p1), len(p2))):
            v1 = p1[i] if i < len(p1) else 0
            v2 = p2[i] if i < len(p2) else 0
            result.append((v1 - v2) % modulus)
        return result
    
    # Degree of polynomial
    def poly_deg(p):
        for i in range(len(p)-1, -1, -1):
            if p[i] % modulus != 0:
                return i
        return -1
    
    # Leading coefficient inverse
    def leading_inv(p):
        deg = poly_deg(p)
        if deg < 0:
            return None
        lc = p[deg] % modulus
        # Find modular inverse of lc mod modulus
        return mod_inverse(lc, modulus)
    
    # Integer modular inverse
    def mod_inverse(a, m):
        a = a % m
        for x in range(1, m):
            if (a * x) % m == 1:
                return x
        return None
    
    # Division step: divide p1 by p2, return quotient
    def poly_div_step(dividend, divisor):
        deg_dividend = poly_deg(dividend)
        deg_divisor = poly_deg(divisor)
        
        if deg_dividend < deg_divisor:
            return [0] * N, dividend
        
        # Quotient term
        deg_diff = deg_dividend - deg_divisor
        lc_dividend = dividend[deg_dividend] % modulus
        lc_divisor = divisor[deg_divisor] % modulus
        lc_div_inv = mod_inverse(lc_divisor, modulus)
        if lc_div_inv is None:
            return None, dividend
        
        q_coeff = (lc_dividend * lc_div_inv) % modulus
        quotient = [0] * (deg_diff + 1)
        quotient[deg_diff] = q_coeff
        
        # Subtract divisor * quotient from dividend
        temp = poly_mul(divisor, quotient)
        remainder = poly_sub(dividend, temp)
        
        return quotient, remainder
    
    # Initialize
    old_r = reduce_mod_xn_minus_1(a_coeffs[:])
    r = reduce_mod_xn_minus_1(b_coeffs[:])
    
    old_s = [1] + [0] * (N-1)
    s = [0] * N
    
    old_t = [0] * N
    t = [1] + [0] * (N-1)
    
    # Extended Euclidean Algorithm
    max_iters = 2 * N  # Safety limit
    for _ in range(max_iters):
        if poly_deg(r) < 0:  # r is zero
            break
        
        # Divide old_r by r
        quotient, remainder = poly_div_step(old_r, r)
        if quotient is None:
            break
        
        # Update r
        old_r, r = r, remainder
        
        # Update s and t
        temp_s = poly_sub(old_s, poly_mul(quotient, s))
        old_s, s = s, temp_s
        
        temp_t = poly_sub(old_t, poly_mul(quotient, t))
        old_t, t = t, temp_t
    
    return old_r, old_s, old_t


def poly_inverse_mod(f_coeffs: List[int], N: int, modulus: int) -> Optional[List[int]]:
    """
    Find f^(-1) mod (modulus, x^N - 1) using Extended GCD.
    
    Args:
        f_coeffs: Coefficients of polynomial f
        N: Ring degree
        modulus: Integer modulus (e.g., p=3 or q=2048)
    
    Returns:
        Coefficients of f^(-1), or None if not invertible
    """
    # Compute GCD of f and (x^N - 1)
    xn_minus_1 = [-1] + [0] * (N-1) + [1]  # Represents x^N - 1
    
    gcd, s, t = poly_ext_gcd(f_coeffs, xn_minus_1, N, modulus)
    
    # Check if gcd is a constant (degree 0)
    deg_gcd = -1
    for i in range(len(gcd)-1, -1, -1):
        if gcd[i] % modulus != 0:
            deg_gcd = i
            break
    
    if deg_gcd > 0:
        # Not invertible
        return None
    
    if deg_gcd < 0:
        # GCD is zero - not invertible
        return None
    
    # GCD is a non-zero constant - f is invertible
    # Need to normalize: inv = s / gcd[0]
    gcd_const = gcd[0] % modulus
    
    # Find modular inverse of gcd_const
    gcd_inv = None
    for x in range(1, modulus):
        if (gcd_const * x) % modulus == 1:
            gcd_inv = x
            break
    
    if gcd_inv is None:
        return None
    
    # f^(-1) = s * gcd_inv
    result = [(c * gcd_inv) % modulus for c in s[:N]]
    
    return result
