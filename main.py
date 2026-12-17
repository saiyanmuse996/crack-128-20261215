from os import listdir, environ
from math import gcd, isqrt

PRIM = int.from_bytes(bytes.fromhex("1dcf29f2b1860c4bea4dfa821fc7e38f0beed4d59b3408ff58c66bb21b2c758c7f7e2075a5011bd8244e7e056f5a74c244cbbd11a995980395503d3b2f143911e6c9573e8c385322a64ba44059905202ab85661ec426b084b4353d3f9cd3f69d5039256a9e18dd4ee79144d354c0f3552577defab15b11ab1b1b1b2e354d97d433ef6b5b658a6f67093fe0d07594b978c0a3feb900816da9117b72fcf798114365311acba13bd5e3b4b0727bb0b1af41cae11777e2dd1999fda0e9963a42a43566e4e51988673942a699a1d28f910c105b2e8554da9a54a07bc691fc5a5a073dee773d30645958644cc509ba78c6f3ecc4214e6871728f26ba5f9815d57acac2ea80c90ddcb85a7623dcfb9de3f86f52a254fcc35bc590b60d7b7c042fc18d706124b19e9ce36350140758df8781b499fa96fb415fa9bb07d3bb3f9f403bf615a9b872b25648d19cdea9fc929d9f4a56914496d5c8629c969b468e8ac6d196fcfe1286f8877afd579d6aa3a4f8cf056a8158753578a21a49a4af92df820233831b6fe2b14e765c863c0de31f7f9343bc80c8c4a2f0b81c8d1a0f300c3b2cb1e60771d93a6066a3e953afe74c13e2bce8c81a90e26f8c02fd62e97cb6d6aee8368a0160cc430d4f06ad38f72d213b2d0571f6b6d0536de7c96906784213ccc29fd7f66c09518def64216d08aa9233495148ec6aa35d6be8e03dae39a7cbc3fdf18dad8254f0e30c3c6bd950e1348ca870d0892f3307a1ebd0bf5203f1408327e7ac7ef60e9eafb6b06c4049f76028af618d0996c27d24bff070059ea2601751ef26219e6692754d23f8a2689bfc16b49ac73b5cdbc3a7e5b75f0b035b187541f960b0362196b2d4087b8d2dad1210b042abdc00c098274ef91e3061c78af54081c6d619515c68e0f1db37ecdaba44b6a8381014f7b9dd2215c907a2428e85fe558f8a88a4bd8a89ca70398cc1192326717eb51056b18c4e6b1136a5e439e1e160e8138326d57608edae1d3625d80a4f66848b71a7f54c626efd2a725aaa977fb6d597c563901bcb577bca18f7521f96cf30343e46cd0e98f561d17981117223dd110136530b3c1676cf144ad6e70dcf14cc1c5ff8b89978b54d394d77e42d8301415c650c53d7d897488d5364dfdae96a73907dcaa3650b36e75f6932f9b674202ea6a6ab3cc40e883aea56d4dcd31d5ee368da9bca70b27d1b94ede3971c446950bf80e6504a9de7dd826f6d2be7c121910724fbc8ece9633bb916252089ce7201db5ba954623ecdab08ddf5e9950544514254918dc2a49c567b42db698ea7c2494e1b321851eac1618642d5d02d54729393824355f2b44193ff173ebd181ebae4646d033a00ce65fcadaefee0d621ea9af6d0ee374bed57d3c2924b8887008a4d4b04890079044cb932dce5b079845f2d6e9a3ecdc42602d5a25ce9268b32c8541fa322a8d8bf5a76795a72f29b8dd9d34b0c0cee332ac9115831264b59dbbd32a087df61f085f4cfad765341410e11d5bce76a4430a6a789facc1bfb46dc5412e1fad589c491e0ba4be2f295685af2afcd6d8d49f804aa8bb585dc3d34da2f9d5857134567438d0ab4e62f254c40eab21274931344e6d31c608a4060ef2b6da6e0966ff163b5d26f1f69bea023ac2c1607879baddb116e92ea6cd4ff9376b42ff09c3110f8f7893eb5def1e9cfa8e688070c78178fdb719774d00287afb693ac06596162b41a5bec947ebb13fe1f54fa2c8212d73b46ec39987fa5269a2ce5132fc10a42a75c799499c9590503c00939c305f3fa0e744071dfad63e01c66ee82921f91dd0abaa60bb95507ce8b777053578f392b02d4f8bea970907ab229152dc98112840808c16a27140cb2dc9544ea2fc015c6e99c3fe31b76a218932958fff4e35df3590fb4086ce054c212a4c4f521428fc79b877268490dd1b5f833561ecd9b623723d4f30b488bd1908e81cf571484d7e9c28c472c15d8144efe1332c5beb3f5e10d573e8c0fd15ea1fde15f728ff39f92af4c6e56520f5d45cff480f07b430574813a8cab73d8608a962a8b48e71bc6a0059cff41f1438524da8beb07b0ed4e07ab32e3b00f362d2991f6b7db8c6029f07bb62728391310bb906e2feff20b67612c444f1ec641f42477d4f12a3f87042f00262ef637a96c465c1d32951cf44349a794f66395ebcbc46ec40381f8f3a8605741f3c7849d469e51983a9d09e9dca379d7f4105abb2906342d3fbb7b3a68fa4d6db0ff83efac965af7720b7949c3eb52dd2654165f1430955a0f540dc7b79d3dc2112af74004a7a856ee3d854446f3a4d594ec22486745cd1fbc9f4e36827b491bd9452971d780dc37a8590f2efb03619f7df79497aeb8ef8d1d7af0f576758004d9aa573a5d6571a57097741d4e552c46dec2a4ef0660b7471957fc4da8a780ab3e401eeac9e79a4ef2f72098f16129affdd72db08e38af3a2ee0fcca56242b11d5cf8a76bc1b9ac4c518dde57fb8c53680e0099eb459196197104a4d2649ecf35166"), "big")
PRIMES = list(map(int, "2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97 101 103 107 109 113 127 131 137 139 149 151 157 163 167 173 179 181 191 193 197 199 211 223 227 229 233 239 241 251 257 263 269 271 277 281 283 293 307 311 313 317 331 337 347 349 353 359 367 373 379 383 389 397 401 409 419 421 431 433 439 443 449 457 461 463 467 479 487 491 499 503 509 521 523 541 547 557 563 569 571 577 587 593 599 601 607 613 617 619 631 641 643 647 653 659 661 673 677 683 691 701 709 719 727 733 739 743 751 757 761 769 773 787 797 809 811 821 823 827 829 839 853 857 859 863 877 881 883 887 907 911 919 929 937 941 947 953 967 971 977 983 991 997 1009 1013 1019 1021 1031 1033 1039 1049 1051 1061 1063 1069 1087 1091 1093 1097 1103 1109 1117 1123 1129 1151 1153 1163 1171 1181 1187 1193 1201 1213 1217 1223 1229 1231 1237 1249 1259 1277 1279 1283 1289 1291 1297 1301 1303 1307 1319 1321 1327 1361 1367 1373 1381 1399 1409 1423 1427 1429 1433 1439 1447 1451 1453 1459 1471 1481 1483 1487 1489 1493 1499 1511 1523 1531 1543 1549 1553 1559 1567 1571 1579 1583 1597 1601 1607 1609 1613 1619 1621 1627 1637 1657 1663 1667 1669 1693 1697 1699 1709 1721 1723 1733 1741 1747 1753 1759 1777 1783 1787 1789 1801 1811 1823 1831 1847 1861 1867 1871 1873 1877 1879 1889 1901 1907 1913 1931 1933 1949 1951 1973 1979 1987 1993 1997 1999 2003 2011 2017 2027 2029 2039 2053 2063 2069 2081 2083 2087 2089 2099 2111 2113 2129 2131 2137 2141 2143 2153 2161 2179 2203 2207 2213 2221 2237 2239 2243 2251 2267 2269 2273 2281 2287 2293 2297 2309 2311 2333 2339 2341 2347 2351 2357 2371 2377 2381 2383 2389 2393 2399 2411 2417 2423 2437 2441 2447 2459 2467 2473 2477 2503 2521 2531 2539 2543 2549 2551 2557 2579 2591 2593 2609 2617 2621 2633 2647 2657 2659 2663 2671 2677 2683 2687 2689 2693 2699 2707 2711 2713 2719 2729 2731 2741 2749 2753 2767 2777 2789 2791 2797 2801 2803 2819 2833 2837 2843 2851 2857 2861 2879 2887 2897 2903 2909 2917 2927 2939 2953 2957 2963 2969 2971 2999 3001 3011 3019 3023 3037 3041 3049 3061 3067 3079 3083 3089 3109 3119 3121 3137 3163 3167 3169 3181 3187 3191 3203 3209 3217 3221 3229 3251 3253 3257 3259 3271 3299 3301 3307 3313 3319 3323 3329 3331 3343 3347 3359 3361 3371 3373 3389 3391 3407 3413 3433 3449 3457 3461 3463 3467 3469 3491 3499 3511 3517 3527 3529 3533 3539 3541 3547 3557 3559 3571 3581 3583 3593 3607 3613 3617 3623 3631 3637 3643 3659 3671 3673 3677 3691 3697 3701 3709 3719 3727 3733 3739 3761 3767 3769 3779 3793 3797 3803 3821 3823 3833 3847 3851 3853 3863 3877 3881 3889 3907 3911 3917 3919 3923 3929 3931 3943 3947 3967 3989 4001 4003 4007 4013 4019 4021 4027 4049 4051 4057 4073 4079 4091 4093 4099 4111 4127 4129 4133 4139 4153 4157 4159 4177 4201 4211 4217 4219 4229 4231 4241 4243 4253 4259 4261 4271 4273 4283 4289 4297 4327 4337 4339 4349 4357 4363 4373 4391 4397 4409 4421 4423 4441 4447 4451 4457 4463 4481 4483 4493 4507 4513 4517 4519 4523 4547 4549 4561 4567 4583 4591 4597 4603 4621 4637 4639 4643 4649 4651 4657 4663 4673 4679 4691 4703 4721 4723 4729 4733 4751 4759 4783 4787 4789 4793 4799 4801 4813 4817 4831 4861 4871 4877 4889 4903 4909 4919 4931 4933 4937 4943 4951 4957 4967 4969 4973 4987 4993 4999 5003 5009 5011 5021 5023 5039 5051 5059 5077 5081 5087 5099 5101 5107 5113 5119 5147 5153 5167 5171 5179 5189 5197 5209 5227 5231 5233 5237 5261 5273 5279 5281 5297 5303 5309 5323 5333 5347 5351 5381 5387 5393 5399 5407 5413 5417 5419 5431 5437 5441 5443 5449 5471 5477 5479 5483 5501 5503 5507 5519 5521 5527 5531 5557 5563 5569 5573 5581 5591 5623 5639 5641 5647 5651 5653 5657 5659 5669 5683 5689 5693 5701 5711 5717 5737 5741 5743 5749 5779 5783 5791 5801 5807 5813 5821 5827 5839 5843 5849 5851 5857 5861 5867 5869 5879 5881 5897 5903 5923 5927 5939 5953 5981 5987 6007 6011 6029 6037 6043 6047 6053 6067 6073 6079 6089 6091 6101 6113 6121 6131 6133 6143 6151 6163 6173 6197 6199 6203 6211 6217 6221 6229 6247 6257 6263 6269 6271 6277 6287 6299 6301 6311 6317 6323 6329 6337 6343 6353 6359 6361 6367 6373 6379 6389 6397 6421 6427 6449 6451 6469 6473 6481 6491 6521 6529 6547 6551 6553 6563 6569 6571 6577 6581 6599 6607 6619 6637 6653 6659 6661 6673 6679 6689 6691 6701 6703 6709 6719 6733 6737 6761 6763 6779 6781 6791 6793 6803 6823 6827 6829 6833 6841 6857 6863 6869 6871 6883 6899 6907 6911 6917 6947 6949 6959 6961 6967 6971 6977 6983 6991 6997 7001 7013 7019 7027 7039 7043 7057 7069 7079 7103 7109 7121 7127 7129 7151 7159 7177 7187 7193 7207 7211 7213 7219 7229 7237 7243 7247 7253 7283 7297 7307 7309 7321 7331 7333 7349 7351 7369 7393 7411 7417 7433 7451 7457 7459 7477 7481 7487 7489 7499 7507 7517 7523 7529 7537 7541 7547 7549 7559 7561 7573 7577 7583 7589 7591 7603 7607 7621 7639 7643 7649 7669 7673 7681 7687 7691 7699 7703 7717 7723 7727 7741 7753 7757 7759 7789 7793 7817 7823 7829 7841 7853 7867 7873 7877 7879 7883 7901 7907 7919 7927 7933 7937 7949 7951 7963 7993 8009 8011 8017 8039 8053 8059 8069 8081 8087 8089 8093 8101 8111 8117 8123 8147 8161 8167 8171 8179 8191 8209 8219 8221 8231 8233 8237 8243 8263 8269 8273 8287 8291 8293 8297 8311 8317 8329 8353 8363 8369 8377 8387 8389 8419 8423 8429 8431 8443 8447 8461 8467 8501 8513 8521 8527 8537 8539 8543 8563 8573 8581 8597 8599 8609 8623 8627 8629 8641 8647 8663 8669 8677 8681 8689 8693 8699 8707 8713 8719 8731 8737 8741 8747 8753 8761 8779 8783 8803 8807 8819 8821 8831 8837 8839 8849 8861 8863 8867 8887 8893 8923 8929 8933 8941 8951 8963 8969 8971 8999 9001 9007 9011 9013 9029 9041 9043 9049 9059 9067 9091 9103 9109 9127 9133 9137 9151 9157 9161 9173 9181 9187 9199 9203 9209 9221 9227 9239 9241 9257 9277 9281 9283 9293 9311 9319 9323 9337 9341 9343 9349 9371 9377 9391 9397 9403 9413 9419 9421 9431 9433 9437 9439 9461 9463 9467 9473 9479 9491 9497 9511 9521 9533 9539 9547 9551 9587 9601 9613 9619 9623 9629 9631 9643 9649 9661 9677 9679 9689 9697 9719 9721 9733 9739 9743 9749 9767 9769 9781 9787 9791 9803 9811 9817 9829 9833 9839 9851 9857 9859 9871 9883 9887 9901 9907 9923 9929 9931 9941 9949 9967 9973".split()))
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def brent(n):
    y = 2
    c = 1
    while True:
        g = 1
        r = 1
        q = 1
        ys = y
        x = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                step = r - k
                if step > 128:
                    step = 128
                for _ in range(step):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += step
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g != n:
                return g
            c += 2
            y = 2
        else:
            return g


def packed_divisors(hard):
    # CRT-packed Pollard-Brent: one rho walk modulo the product of a group
    # of moduli advances every component at once; a batched gcd against the
    # product extracts a factor for whichever components have collided.
    res = {}
    hard = sorted(hard)
    # Pairs, not larger groups: measured on the practice sets and on
    # synthetic semiprime batches, packing two moduli per walk beats
    # eight by a wide margin on the hard cases (the product stays
    # narrow enough that each step is cheap), at a small cost on
    # easy triple products.
    for start in range(0, len(hard), 2):
        group = hard[start:start + 2]
        mod = 1
        for n in group:
            mod *= n
        y = 2
        q = 1
        r = 1
        while group:
            x = y
            for _ in range(r):
                y = (y * y + 1) % mod
            k = 0
            solved = []
            while k < r and not solved:
                ys = y
                step = r - k
                if step > 128:
                    step = 128
                for _ in range(step):
                    y = (y * y + 1) % mod
                    q = q * (x - y) % mod
                g = gcd(q, mod)
                k += step
                if g > 1:
                    for n in group:
                        gn = gcd(g, n)
                        if 1 < gn < n:
                            res[n] = gn
                            solved.append(n)
                        elif gn == n:
                            yi = ys % n
                            xi = x % n
                            d = 1
                            while d == 1:
                                yi = (yi * yi + 1) % n
                                d = gcd(xi - yi, n)
                            res[n] = d if d < n else brent(n)
                            solved.append(n)
                    if not solved:
                        for n in group:
                            res[n] = brent(n)
                        solved = list(group)
            if solved:
                group = [n for n in group if n not in res]
                if not group:
                    break
                mod = 1
                for n in group:
                    mod *= n
                y %= mod
                q = 1
                r = 1
                continue
            r <<= 1
            if r > 1 << 22:
                for n in group:
                    res[n] = brent(n)
                break
    return res


def strip_small(x):
    out = []
    g = gcd(x, PRIM)
    if g > 1:
        for p in PRIMES:
            if p * p > g:
                break
            if g % p == 0:
                while x % p == 0:
                    x //= p
                    out.append(p)
                while g % p == 0:
                    g //= p
                if g == 1:
                    break
        if g > 1:
            p = g
            while x % p == 0:
                x //= p
                out.append(p)
    return x, out


def solve_all(nums):
    outs = [None] * len(nums)
    work = []
    cache = {}
    for i, x in enumerate(nums):
        if x in cache:
            outs[i] = cache[x]
            continue
        rest, out = strip_small(x)
        outs[i] = out
        if rest > 1:
            work.append((i, rest))
    while work:
        hard = {}
        nxt = []
        for i, n in work:
            if n == 1:
                continue
            r = isqrt(n)
            if r * r == n:
                nxt.append((i, r))
                nxt.append((i, r))
                continue
            if is_prime(n):
                outs[i].append(n)
                continue
            c = round(n ** (1 / 3))
            for cand in (c - 2, c - 1, c, c + 1, c + 2):
                if cand > 1 and cand * cand * cand == n:
                    nxt.append((i, cand))
                    nxt.append((i, cand))
                    nxt.append((i, cand))
                    break
            else:
                hard.setdefault(n, []).append(i)
        work = nxt
        if hard:
            divs = packed_divisors(list(hard))
            for n, idxs in hard.items():
                d = divs[n]
                for i in idxs:
                    work.append((i, d))
                    work.append((i, n // d))
    lines = []
    for i, x in enumerate(nums):
        if isinstance(outs[i], str):
            lines.append(outs[i])
        else:
            s = " ".join(map(str, sorted(outs[i])))
            cache[x] = s
            lines.append(s)
    return lines


in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = listdir(in_dir)[0]
with open(in_dir + "/" + name, "rb") as f:
    data = f.read()
nums = list(map(int, data.split()))
with open(out_dir + "/" + name[:-3] + ".out", "w") as f:
    f.write("\n".join(solve_all(nums[1:])))
