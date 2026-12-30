/*
 * Zero-libm C99 rigorous interval certifier for Theorem 3 (nu = 20 counterexample).
 *
 * Uses exact 384-bit signed-magnitude fixed-point outward-rounded interval
 * arithmetic (Q128.256: 4 integer 32-bit limbs, 8 fractional 32-bit limbs;
 * resolution 2^-256 ~ 8.6e-78) with ZERO <math.h> / libm dependencies and
 * ZERO FMA instructions (-ffp-contract=off -mno-fma -fno-builtin).
 *
 * Usage:
 *   cert_nu20_interval                 (runs full certification, exits 0 on pass)
 *   cert_nu20_interval --selftest      (runs control + 4 sabotage mutants)
 *   cert_nu20_interval --sabotage <1..4>  (runs a single sabotage mutant, must exit non-zero)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NLIMBS 12
#define FRAC_LIMBS 8
#define J_DEG 80

typedef struct {
    int neg;               /* 0 = non-negative, 1 = negative */
    uint32_t d[NLIMBS];    /* little-endian base 2^32; value = (-1)^neg * sum d[i] * 2^(32*(i - FRAC_LIMBS)) */
} fx_t;

typedef struct {
    fx_t lo;
    fx_t hi;
} iv_t;

static int fx_is_zero(const fx_t *a) {
    for (int i = 0; i < NLIMBS; i++) {
        if (a->d[i] != 0) return 0;
    }
    return 1;
}

static fx_t fx_zero(void) {
    fx_t r;
    memset(&r, 0, sizeof(r));
    return r;
}

static fx_t fx_from_u64(uint64_t v) {
    fx_t r = fx_zero();
    r.d[FRAC_LIMBS] = (uint32_t)(v & 0xFFFFFFFFULL);
    r.d[FRAC_LIMBS + 1] = (uint32_t)(v >> 32);
    return r;
}

static fx_t fx_neg(fx_t a) {
    if (!fx_is_zero(&a)) a.neg = !a.neg;
    return a;
}

static fx_t fx_abs(fx_t a) {
    a.neg = 0;
    return a;
}

static int fx_cmp_mag(const fx_t *a, const fx_t *b) {
    for (int i = NLIMBS - 1; i >= 0; i--) {
        if (a->d[i] < b->d[i]) return -1;
        if (a->d[i] > b->d[i]) return 1;
    }
    return 0;
}

static int fx_cmp(const fx_t *a, const fx_t *b) {
    int az = fx_is_zero(a);
    int bz = fx_is_zero(b);
    if (az && bz) return 0;
    if (az) return b->neg ? 1 : -1;
    if (bz) return a->neg ? -1 : 1;
    if (a->neg != b->neg) return a->neg ? -1 : 1;
    int m = fx_cmp_mag(a, b);
    return a->neg ? -m : m;
}

static fx_t fx_add_mag(const fx_t *a, const fx_t *b, int *ovf) {
    fx_t r = fx_zero();
    uint64_t carry = 0;
    for (int i = 0; i < NLIMBS; i++) {
        uint64_t s = (uint64_t)a->d[i] + (uint64_t)b->d[i] + carry;
        r.d[i] = (uint32_t)(s & 0xFFFFFFFFULL);
        carry = s >> 32;
    }
    if (ovf) *ovf = (carry != 0);
    return r;
}

/* Precondition: |a| >= |b| */
static fx_t fx_sub_mag(const fx_t *a, const fx_t *b) {
    fx_t r = fx_zero();
    uint64_t borrow = 0;
    for (int i = 0; i < NLIMBS; i++) {
        uint64_t ai = a->d[i];
        uint64_t bi = (uint64_t)b->d[i] + borrow;
        if (ai >= bi) {
            r.d[i] = (uint32_t)(ai - bi);
            borrow = 0;
        } else {
            r.d[i] = (uint32_t)((1ULL << 32) + ai - bi);
            borrow = 1;
        }
    }
    return r;
}

static fx_t fx_add(const fx_t *a, const fx_t *b, int *ovf) {
    if (fx_is_zero(a)) { if (ovf) *ovf = 0; return *b; }
    if (fx_is_zero(b)) { if (ovf) *ovf = 0; return *a; }
    if (a->neg == b->neg) {
        fx_t r = fx_add_mag(a, b, ovf);
        r.neg = a->neg;
        return r;
    }
    if (ovf) *ovf = 0;
    int c = fx_cmp_mag(a, b);
    if (c == 0) return fx_zero();
    if (c > 0) {
        fx_t r = fx_sub_mag(a, b);
        r.neg = a->neg;
        return r;
    } else {
        fx_t r = fx_sub_mag(b, a);
        r.neg = b->neg;
        return r;
    }
}

static fx_t fx_sub(const fx_t *a, const fx_t *b, int *ovf) {
    fx_t nb = fx_neg(*b);
    return fx_add(a, &nb, ovf);
}

static void fx_bump_up_mag(fx_t *a, int *ovf) {
    uint64_t carry = 1;
    for (int i = 0; i < NLIMBS; i++) {
        uint64_t s = (uint64_t)a->d[i] + carry;
        a->d[i] = (uint32_t)(s & 0xFFFFFFFFULL);
        carry = s >> 32;
    }
    if (ovf) *ovf = (carry != 0);
}

/* Multiply two fixed-point numbers; round toward -inf (dir = -1) or +inf (dir = +1). */
static fx_t fx_mul_dir(const fx_t *a, const fx_t *b, int dir, int *ovf) {
    uint32_t prod[2 * NLIMBS];
    memset(prod, 0, sizeof(prod));
    for (int i = 0; i < NLIMBS; i++) {
        if (a->d[i] == 0) continue;
        uint64_t carry = 0;
        for (int j = 0; j < NLIMBS; j++) {
            uint64_t p = (uint64_t)a->d[i] * (uint64_t)b->d[j] + (uint64_t)prod[i + j] + carry;
            prod[i + j] = (uint32_t)(p & 0xFFFFFFFFULL);
            carry = p >> 32;
        }
        int k = i + NLIMBS;
        while (carry && k < 2 * NLIMBS) {
            uint64_t s = (uint64_t)prod[k] + carry;
            prod[k] = (uint32_t)(s & 0xFFFFFFFFULL);
            carry = s >> 32;
            k++;
        }
    }
    int overflow = 0;
    for (int i = FRAC_LIMBS + NLIMBS; i < 2 * NLIMBS; i++) {
        if (prod[i] != 0) overflow = 1;
    }
    int inexact = 0;
    for (int i = 0; i < FRAC_LIMBS; i++) {
        if (prod[i] != 0) inexact = 1;
    }
    fx_t r = fx_zero();
    for (int i = 0; i < NLIMBS; i++) {
        r.d[i] = prod[i + FRAC_LIMBS];
    }
    int rneg = (a->neg != b->neg);
    if (fx_is_zero(&r) && !inexact) {
        if (ovf) *ovf = overflow;
        return fx_zero();
    }
    r.neg = rneg;
    /* Outward rounding when truncated bits are nonzero */
    if (inexact) {
        if ((dir > 0 && !rneg) || (dir < 0 && rneg)) {
            int ov2 = 0;
            fx_bump_up_mag(&r, &ov2);
            if (ov2) overflow = 1;
        }
    }
    if (fx_is_zero(&r)) r.neg = 0;
    if (ovf) *ovf = overflow;
    return r;
}

/* Divide fixed-point number by positive uint64_t q; round toward -inf (dir=-1) or +inf (dir=+1). */
static fx_t fx_div_u64_dir(const fx_t *a, uint64_t q, int dir) {
    if (q == 0) {
        fprintf(stderr, "FATAL: division by zero\n");
        exit(2);
    }
    fx_t r = fx_zero();
    uint64_t rem = 0;
    /* Note: q <= 10^9 so (rem << 32) | limb fits comfortably if q < 2^32.
     * To support any uint64_t q without 128-bit division, divide limb-by-limb via 32-bit or bit-by-bit when q >= 2^32. */
    if (q <= 0xFFFFFFFFULL) {
        for (int i = NLIMBS - 1; i >= 0; i--) {
            uint64_t cur = (rem << 32) | (uint64_t)a->d[i];
            r.d[i] = (uint32_t)(cur / q);
            rem = cur % q;
        }
    } else {
        /* Binary long division on 384 bits */
        for (int i = NLIMBS - 1; i >= 0; i--) {
            uint32_t qlimb = 0;
            for (int bit = 31; bit >= 0; bit--) {
                int msb = (rem >> 63) & 1;
                rem = (rem << 1) | ((a->d[i] >> bit) & 1U);
                if (msb || rem >= q) {
                    rem -= q;
                    qlimb |= (1U << bit);
                }
            }
            r.d[i] = qlimb;
        }
    }
    r.neg = a->neg;
    if (rem != 0) {
        if ((dir > 0 && !r.neg) || (dir < 0 && r.neg)) {
            int ov2 = 0;
            fx_bump_up_mag(&r, &ov2);
        }
    }
    if (fx_is_zero(&r)) r.neg = 0;
    return r;
}

/* Divide positive a by positive b; round toward dir (-1 or +1). Uses 384+256 bit binary long division. */
static fx_t fx_div_pos_dir(const fx_t *a, const fx_t *b, int dir) {
    if (fx_is_zero(b) || a->neg || b->neg) {
        fprintf(stderr, "FATAL: invalid fx_div_pos_dir\n");
        exit(2);
    }
    /* Shift dividend up by FRAC_LIMBS limbs = 256 bits -> 20 limbs total (640 bits) */
    uint32_t rem[NLIMBS + 1];
    memset(rem, 0, sizeof(rem));
    fx_t q = fx_zero();
    int total_bits = (NLIMBS + FRAC_LIMBS) * 32;
    for (int bit = total_bits - 1; bit >= 0; bit--) {
        /* rem = (rem << 1) | bit_of_shifted_a */
        uint32_t carry = 0;
        int src_bit = bit - FRAC_LIMBS * 32;
        if (src_bit >= 0) {
            int limb = src_bit / 32;
            int off = src_bit % 32;
            carry = (a->d[limb] >> off) & 1U;
        }
        for (int i = 0; i <= NLIMBS; i++) {
            uint32_t next_carry = (rem[i] >> 31) & 1U;
            rem[i] = (rem[i] << 1) | carry;
            carry = next_carry;
        }
        /* Compare rem (NLIMBS+1) >= b (NLIMBS) */
        int ge = (rem[NLIMBS] != 0);
        if (!ge) {
            ge = 1;
            for (int i = NLIMBS - 1; i >= 0; i--) {
                if (rem[i] < b->d[i]) { ge = 0; break; }
                if (rem[i] > b->d[i]) { ge = 1; break; }
            }
        }
        if (ge) {
            uint64_t borrow = 0;
            for (int i = 0; i < NLIMBS; i++) {
                uint64_t ri = rem[i];
                uint64_t bi = (uint64_t)b->d[i] + borrow;
                if (ri >= bi) {
                    rem[i] = (uint32_t)(ri - bi);
                    borrow = 0;
                } else {
                    rem[i] = (uint32_t)((1ULL << 32) + ri - bi);
                    borrow = 1;
                }
            }
            rem[NLIMBS] = (uint32_t)(rem[NLIMBS] - borrow);
            if (bit >= NLIMBS * 32) {
                fprintf(stderr, "FATAL: division overflow\n");
                exit(2);
            }
            q.d[bit / 32] |= (1U << (bit % 32));
        }
    }
    int inexact = 0;
    for (int i = 0; i <= NLIMBS; i++) {
        if (rem[i] != 0) inexact = 1;
    }
    if (inexact && dir > 0) {
        int ov2 = 0;
        fx_bump_up_mag(&q, &ov2);
    }
    return q;
}

static iv_t iv_from_rat(uint64_t num, uint64_t den) {
    fx_t f = fx_from_u64(num);
    iv_t r;
    r.lo = fx_div_u64_dir(&f, den, -1);
    r.hi = fx_div_u64_dir(&f, den, +1);
    return r;
}

static iv_t iv_from_u64(uint64_t v) {
    iv_t r;
    r.lo = fx_from_u64(v);
    r.hi = r.lo;
    return r;
}

static iv_t iv_neg(iv_t a) {
    iv_t r;
    r.lo = fx_neg(a.hi);
    r.hi = fx_neg(a.lo);
    return r;
}

static iv_t iv_add(iv_t a, iv_t b) {
    int ov1 = 0, ov2 = 0;
    iv_t r;
    r.lo = fx_add(&a.lo, &b.lo, &ov1);
    r.hi = fx_add(&a.hi, &b.hi, &ov2);
    if (ov1 || ov2) { fprintf(stderr, "FATAL: iv_add overflow\n"); exit(2); }
    return r;
}

static iv_t iv_sub(iv_t a, iv_t b) {
    int ov1 = 0, ov2 = 0;
    iv_t r;
    r.lo = fx_sub(&a.lo, &b.hi, &ov1);
    r.hi = fx_sub(&a.hi, &b.lo, &ov2);
    if (ov1 || ov2) { fprintf(stderr, "FATAL: iv_sub overflow\n"); exit(2); }
    return r;
}

static fx_t fx_min(fx_t a, fx_t b) { return fx_cmp(&a, &b) <= 0 ? a : b; }
static fx_t fx_max(fx_t a, fx_t b) { return fx_cmp(&a, &b) >= 0 ? a : b; }

static iv_t iv_mul(iv_t a, iv_t b) {
    int ov = 0;
    fx_t p1_lo = fx_mul_dir(&a.lo, &b.lo, -1, &ov); if (ov) exit(2);
    fx_t p2_lo = fx_mul_dir(&a.lo, &b.hi, -1, &ov); if (ov) exit(2);
    fx_t p3_lo = fx_mul_dir(&a.hi, &b.lo, -1, &ov); if (ov) exit(2);
    fx_t p4_lo = fx_mul_dir(&a.hi, &b.hi, -1, &ov); if (ov) exit(2);

    fx_t p1_hi = fx_mul_dir(&a.lo, &b.lo, +1, &ov); if (ov) exit(2);
    fx_t p2_hi = fx_mul_dir(&a.lo, &b.hi, +1, &ov); if (ov) exit(2);
    fx_t p3_hi = fx_mul_dir(&a.hi, &b.lo, +1, &ov); if (ov) exit(2);
    fx_t p4_hi = fx_mul_dir(&a.hi, &b.hi, +1, &ov); if (ov) exit(2);

    iv_t r;
    r.lo = fx_min(fx_min(p1_lo, p2_lo), fx_min(p3_lo, p4_lo));
    r.hi = fx_max(fx_max(p1_hi, p2_hi), fx_max(p3_hi, p4_hi));
    return r;
}

static iv_t iv_div_u64(iv_t a, uint64_t q) {
    iv_t r;
    r.lo = fx_div_u64_dir(&a.lo, q, -1);
    r.hi = fx_div_u64_dir(&a.hi, q, +1);
    return r;
}

/* Precondition: a >= 0, b > 0 */
static iv_t iv_div_pos(iv_t a, iv_t b) {
    if (a.lo.neg || b.lo.neg || fx_is_zero(&b.lo)) {
        fprintf(stderr, "FATAL: iv_div_pos precondition failed\n");
        exit(2);
    }
    iv_t r;
    r.lo = fx_div_pos_dir(&a.lo, &b.hi, -1);
    r.hi = fx_div_pos_dir(&a.hi, &b.lo, +1);
    return r;
}

static iv_t iv_pow_u32(iv_t base, uint32_t exp) {
    iv_t r = iv_from_u64(1);
    iv_t cur = base;
    while (exp > 0) {
        if (exp & 1U) r = iv_mul(r, cur);
        exp >>= 1;
        if (exp > 0) cur = iv_mul(cur, cur);
    }
    return r;
}

static fx_t iv_abs_hi(iv_t a) {
    fx_t al = fx_abs(a.lo);
    fx_t ah = fx_abs(a.hi);
    return fx_max(al, ah);
}

/* Print exact outward-rounded fixed-point decimal [lo, hi] using 384-bit limbs (zero double rounding). */
static void print_scaled_fx_dir(const fx_t *a, uint64_t scale_u64, int decimals, int dir) {
    fx_t s = fx_from_u64(scale_u64);
    int ov = 0;
    fx_t y = fx_mul_dir(a, &s, dir, &ov);
    if (ov || y.d[FRAC_LIMBS + 2] != 0 || y.d[FRAC_LIMBS + 3] != 0) {
        fprintf(stderr, "FATAL: display scale overflow\n");
        exit(2);
    }
    uint64_t q = ((uint64_t)y.d[FRAC_LIMBS + 1] << 32) | (uint64_t)y.d[FRAC_LIMBS];
    int has_frac = 0;
    for (int i = 0; i < FRAC_LIMBS; i++) {
        if (y.d[i] != 0) { has_frac = 1; break; }
    }
    int is_neg = y.neg && !(q == 0 && !has_frac);
    uint64_t mag = q;
    if (dir < 0 && is_neg && has_frac) mag += 1ULL;
    if (dir > 0 && !is_neg && has_frac) mag += 1ULL;
    if (mag == 0) is_neg = 0;
    uint64_t ip = mag / scale_u64;
    uint64_t fp = mag % scale_u64;
    printf("%s%llu.%0*llu", is_neg ? "-" : "+", (unsigned long long)ip, decimals, (unsigned long long)fp);
}

static void print_iv_out10(const char *prefix, iv_t v, const char *suffix) {
    printf("%s[", prefix);
    print_scaled_fx_dir(&v.lo, 10000000000ULL, 10, -1);
    printf(", ");
    print_scaled_fx_dir(&v.hi, 10000000000ULL, 10, +1);
    printf("]%s\n", suffix);
}

static void print_p_out18(const char *label, iv_t p, const char *sign_str) {
    printf("  %-14s in [", label);
    print_scaled_fx_dir(&p.lo, 1000000000000000000ULL, 18, -1);
    printf(", ");
    print_scaled_fx_dir(&p.hi, 1000000000000000000ULL, 18, +1);
    printf("] (%s)\n", sign_str);
}

typedef struct {
    iv_t p_inf;
    iv_t s42_inf;
    iv_t s43_inf;
    iv_t t81_abs;
} eval_res_t;

static eval_res_t eval_nu20_at(iv_t x, int j_deg, int skip_tail) {
    iv_t x2 = iv_mul(x, x);
    iv_t t[J_DEG + 2];
    t[0] = iv_from_u64(1);
    iv_t sum = t[0];
    iv_t abs_sum = t[0];

    for (int j = 1; j <= j_deg + 1; j++) {
        uint64_t denom = 4ULL * (uint64_t)j * (uint64_t)(20 + j);
        iv_t term = iv_neg(iv_div_u64(iv_mul(x2, t[j - 1]), denom));
        t[j] = term;
        if (j <= j_deg) {
            sum = iv_add(sum, term);
        }
        iv_t ta;
        ta.lo = fx_zero();
        ta.hi = iv_abs_hi(term);
        abs_sum = iv_add(abs_sum, ta);
    }

    iv_t t_tail_bound;
    t_tail_bound.lo = fx_zero();
    t_tail_bound.hi = iv_abs_hi(t[j_deg + 1]);

    iv_t p_inf = sum;
    if (!skip_tail) {
        iv_t err_iv;
        err_iv.lo = fx_neg(t_tail_bound.hi);
        err_iv.hi = t_tail_bound.hi;
        p_inf = iv_add(sum, err_iv);
    }

    /* Convolution c[k] = sum_{i+j=k} t[i]*t[j] */
    iv_t conv[2 * J_DEG + 1];
    for (int k = 0; k <= 2 * j_deg; k++) conv[k] = iv_from_u64(0);
    for (int i = 0; i <= j_deg; i++) {
        for (int j = 0; j <= j_deg; j++) {
            conv[i + j] = iv_add(conv[i + j], iv_mul(t[i], t[j]));
        }
    }

    iv_t s42 = iv_from_u64(0);
    iv_t s43 = iv_from_u64(0);
    for (int k = 0; k <= 2 * j_deg; k++) {
        s42 = iv_add(s42, iv_div_u64(conv[k], (uint64_t)(42 + 2 * k)));
        s43 = iv_add(s43, iv_div_u64(conv[k], (uint64_t)(43 + 2 * k)));
    }

    if (!skip_tail) {
        /* |P_inf(y)^2 - P_J(y)^2| <= 2 * |t_{J+1}(x)| * sum_{j=0}^{J+1} |t_j(x)| */
        iv_t num_err = iv_mul(iv_mul(iv_from_u64(2), t_tail_bound), abs_sum);
        iv_t err42 = iv_div_u64(num_err, 42);
        iv_t err43 = iv_div_u64(num_err, 43);
        iv_t w42 = { fx_neg(err42.hi), err42.hi };
        iv_t w43 = { fx_neg(err43.hi), err43.hi };
        s42 = iv_add(s42, w42);
        s43 = iv_add(s43, w43);
    }

    eval_res_t res;
    res.p_inf = p_inf;
    res.s42_inf = s42;
    res.s43_inf = s43;
    res.t81_abs = t_tail_bound;
    return res;
}

static int iv_strict_sign(iv_t a) {
    fx_t z = fx_zero();
    if (fx_cmp(&a.lo, &z) > 0) return +1;
    if (fx_cmp(&a.hi, &z) < 0) return -1;
    return 0;
}

static int run_cert(int sabotage_mode, int quiet) {
    int j_deg = J_DEG;
    int skip_tail = 0;

    /* Rational bracket endpoints */
    iv_t x0 = iv_from_rat(225, 10);
    iv_t z1_lo = iv_from_rat(2541714081ULL, 100000000ULL);
    iv_t z1_hi = iv_from_rat(2541714082ULL, 100000000ULL);
    iv_t x_mid = iv_from_rat(277, 10);
    iv_t z2_lo = iv_from_rat(2996160379ULL, 100000000ULL);
    iv_t z2_hi = iv_from_rat(2996160380ULL, 100000000ULL);
    iv_t r_cap = iv_from_rat(14, 10);
    int use_opposite_slope = 0;

    if (sabotage_mode == 1) {
        /* Mutant 1: invalid z1_lo on negative side of root */
        z1_lo = iv_from_rat(2542000000ULL, 100000000ULL);
    } else if (sabotage_mode == 2) {
        /* Mutant 2: under-truncated degree J = 10 */
        j_deg = 10;
    } else if (sabotage_mode == 3) {
        /* Mutant 3: test opposite slope V = c*r (moments 1 - m_i), which must FAIL > 0 */
        use_opposite_slope = 1;
    } else if (sabotage_mode == 4) {
        /* Mutant 4: corrupted outward bracket / inverted R_cap */
        r_cap = iv_from_rat(130, 100);
    }

    /* Check interval invariants */
    if (fx_cmp(&z1_lo.lo, &z1_hi.hi) > 0 || fx_cmp(&z2_lo.lo, &z2_hi.hi) > 0) {
        if (!quiet) printf("FAIL: inverted bracket\n");
        return 1;
    }

    /* Verify turning point x0^2 > 399.75 and Sturm gap spacing < 3.14159 */
    iv_t x0_sq = iv_mul(x0, x0);
    iv_t turn_sq = iv_from_rat(39975, 100);
    if (fx_cmp(&x0_sq.lo, &turn_sq.hi) <= 0) {
        if (!quiet) printf("FAIL: x0^2 <= 399.75\n");
        return 1;
    }
    iv_t pi_lo = iv_from_rat(314159, 100000);
    iv_t g1 = iv_sub(z1_hi, x0);
    iv_t g2 = iv_sub(x_mid, z1_lo);
    iv_t g3 = iv_sub(z2_hi, x_mid);
    if (fx_cmp(&g1.hi, &pi_lo.lo) >= 0 || fx_cmp(&g2.hi, &pi_lo.lo) >= 0 || fx_cmp(&g3.hi, &pi_lo.lo) >= 0) {
        if (!quiet) printf("FAIL: Sturm gap >= pi_lo\n");
        return 1;
    }

    eval_res_t e_x0 = eval_nu20_at(x0, j_deg, skip_tail);
    eval_res_t e_1l = eval_nu20_at(z1_lo, j_deg, skip_tail);
    eval_res_t e_1h = eval_nu20_at(z1_hi, j_deg, skip_tail);
    eval_res_t e_xm = eval_nu20_at(x_mid, j_deg, skip_tail);
    eval_res_t e_2l = eval_nu20_at(z2_lo, j_deg, skip_tail);
    eval_res_t e_2h = eval_nu20_at(z2_hi, j_deg, skip_tail);

    int s_x0 = iv_strict_sign(e_x0.p_inf);
    int s_1l = iv_strict_sign(e_1l.p_inf);
    int s_1h = iv_strict_sign(e_1h.p_inf);
    int s_xm = iv_strict_sign(e_xm.p_inf);
    int s_2l = iv_strict_sign(e_2l.p_inf);
    int s_2h = iv_strict_sign(e_2h.p_inf);

    if (!(s_x0 == +1 && s_1l == +1 && s_1h == -1 && s_xm == -1 && s_2l == -1 && s_2h == +1)) {
        if (!quiet) printf("FAIL: sign pattern (%d,%d,%d,%d,%d,%d)\n", s_x0, s_1l, s_1h, s_xm, s_2l, s_2h);
        return 1;
    }

    /* Monotonicity of I_d(z) = z^d * S_d(z) on [z_lo, z_hi]:
     * I_43(z) / (z * I_42(z)) lies in [(z_lo/z_hi)^43 * (S43_lo/S42_hi), (z_hi/z_lo)^43 * (S43_hi/S42_lo)],
     * avoiding 10^63 intermediate powers of z while preserving the exact outward monotonicity bracket. */
    iv_t r1_dn = iv_pow_u32(iv_div_pos(z1_lo, z1_hi), 43);
    iv_t r1_up = iv_pow_u32(iv_div_pos(z1_hi, z1_lo), 43);
    iv_t s1_ratio_lo = iv_div_pos(e_1l.s43_inf, e_1h.s42_inf);
    iv_t s1_ratio_hi = iv_div_pos(e_1h.s43_inf, e_1l.s42_inf);
    iv_t ratio1 = { iv_mul(r1_dn, s1_ratio_lo).lo, iv_mul(r1_up, s1_ratio_hi).hi };

    iv_t r2_dn = iv_pow_u32(iv_div_pos(z2_lo, z2_hi), 43);
    iv_t r2_up = iv_pow_u32(iv_div_pos(z2_hi, z2_lo), 43);
    iv_t s2_ratio_lo = iv_div_pos(e_2l.s43_inf, e_2h.s42_inf);
    iv_t s2_ratio_hi = iv_div_pos(e_2h.s43_inf, e_2l.s42_inf);
    iv_t ratio2 = { iv_mul(r2_dn, s2_ratio_lo).lo, iv_mul(r2_up, s2_ratio_hi).hi };

    iv_t z1_iv = { z1_lo.lo, z1_hi.hi };
    iv_t z2_iv = { z2_lo.lo, z2_hi.hi };

    iv_t one = iv_from_u64(1);
    iv_t m1 = iv_sub(one, ratio1);
    iv_t m2 = iv_sub(one, ratio2);
    iv_t z_ratio = iv_div_pos(z2_iv, z1_iv);
    iv_t R0 = iv_mul(z_ratio, z_ratio);

    iv_t m1_min = iv_from_rat(1388, 10000);
    iv_t m1_max = iv_from_rat(1390, 10000);
    iv_t m2_min = iv_from_rat(2126, 10000);
    iv_t m2_max = iv_from_rat(2129, 10000);

    if (fx_cmp(&m1.lo, &m1_min.hi) <= 0 || fx_cmp(&m1.hi, &m1_max.lo) >= 0) {
        if (!quiet) printf("FAIL: m1 bracket\n");
        return 1;
    }
    if (fx_cmp(&m2.lo, &m2_min.hi) <= 0 || fx_cmp(&m2.hi, &m2_max.lo) >= 0) {
        if (!quiet) printf("FAIL: m2 bracket\n");
        return 1;
    }
    if (fx_cmp(&R0.hi, &r_cap.lo) > 0) {
        if (!quiet) printf("FAIL: R0 > r_cap\n");
        return 1;
    }

    iv_t diff = use_opposite_slope
        ? iv_sub(iv_sub(one, m2), iv_mul(R0, iv_sub(one, m1)))
        : iv_sub(m2, iv_mul(R0, m1));

    fx_t z = fx_zero();
    if (fx_cmp(&diff.lo, &z) <= 0) {
        if (!quiet) printf("FAIL: derivative numerator <= 0\n");
        return 1;
    }

    if (!quiet) {
        printf("C99 zero-libm Q128.256 interval certifier (nu=20, J=%d)\n", j_deg);
        print_p_out18("P(x0=22.5)", e_x0.p_inf, "+");
        print_p_out18("P(z1_lo)", e_1l.p_inf, "+");
        print_p_out18("P(z1_hi)", e_1h.p_inf, "-");
        print_p_out18("P(x_mid=27.7)", e_xm.p_inf, "-");
        print_p_out18("P(z2_lo)", e_2l.p_inf, "-");
        print_p_out18("P(z2_hi)", e_2h.p_inf, "+");
        print_iv_out10("  m1             in ", m1, "");
        print_iv_out10("  m2             in ", m2, "");
        print_iv_out10("  R0             in ", R0, "");
        print_iv_out10("  m2 - R0*m1     in ", diff, " > 0");
        printf("PASS: nu=20 counterexample interval certificate verified\n");
    }
    return 0;
}

static int run_selftest(void) {
    int rc_control = run_cert(0, 1);
    if (rc_control != 0) {
        printf("FAIL selftest: unsabotaged control failed\n");
        return 1;
    }
    printf("selftest: unsabotaged control PASS (exit 0)\n");

    const char *names[4] = {
        "mutant1_bad_z1_lo",
        "mutant2_low_deg_J10",
        "mutant3_opposite_slope",
        "mutant4_tight_R_cap"
    };
    for (int m = 1; m <= 4; m++) {
        int rc_mut = run_cert(m, 1);
        if (rc_mut == 0) {
            printf("FAIL selftest: sabotaged %s unexpectedly passed\n", names[m - 1]);
            return 1;
        }
        printf("selftest: sabotaged %s REJECTED as expected (exit %d)\n", names[m - 1], rc_mut);
    }
    printf("PASS: selftest control + 4/4 sabotage mutants verified\n");
    return 0;
}

int main(int argc, char **argv) {
    if (argc == 1) {
        return run_cert(0, 0);
    }
    if (argc == 2 && strcmp(argv[1], "--selftest") == 0) {
        return run_selftest();
    }
    if (argc == 3 && strcmp(argv[1], "--sabotage") == 0) {
        int mode = atoi(argv[2]);
        if (mode < 1 || mode > 4) {
            fprintf(stderr, "invalid sabotage mode %d\n", mode);
            return 2;
        }
        return run_cert(mode, 0);
    }
    fprintf(stderr, "Usage: %s [--selftest | --sabotage 1..4]\n", argv[0]);
    return 2;
}
