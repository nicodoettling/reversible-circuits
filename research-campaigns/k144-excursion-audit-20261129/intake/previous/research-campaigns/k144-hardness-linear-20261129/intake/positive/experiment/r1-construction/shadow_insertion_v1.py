"""Linear-schedule S2 compiler and its matched certificate/mirror distinguisher."""
from secrets import randbits

from gp1_v1 import Decoder, SuffixMachine, dictionary, mixed_word, root_word


def balanced_expression(factors):
    if len(factors) == 1:
        return factors[0]
    k = len(factors) // 2
    return balanced_expression(factors[:k]), balanced_expression(factors[k:])


def parameter_header(t):
    factors = ("B", "A") + ("B",) * t + ("G",)
    return root_word(0, 0, 1, balanced_expression(factors))


def modulo_choice(bound, security, bits):
    return bits(bound.bit_length() + security) % bound


def conjugator(length, security, bits):
    rank = modulo_choice(144 ** length, security, bits)
    word = [0] * length
    for i in reversed(range(length)):
        rank, word[i] = divmod(rank, 144)
    return tuple(word)


def choose_header(s, width, bits):
    selector = bits(2)
    if selector == 2 and width >= 622:
        return mixed_word()
    if selector == 3:
        tape = bits(width)
        j = 0
        while j < width and tape & 1:
            j += 1
            tape >>= 1
        t = 15 + j
        if j < width and t < s:
            proposal = parameter_header(t)
            if len(proposal) <= width:
                return proposal
    return ()


def sample(s, bits=randbits):
    if type(s) is not int or s < 15:
        raise ValueError("fixed K144 needs integer s >= 15")
    m, security = 36 * s, 18 * s
    arm = s.bit_length() ** 2
    width = 2 * arm
    blocks, residue = divmod(m, 4 * arm)
    cache = {}

    def filler(size):
        if size not in cache:
            cache[size] = Decoder(SuffixMachine(dictionary(size)), size)
        decoder = cache[size]
        count = decoder.empty[size]
        for _ in range(security + 1):
            index = bits((count - 1).bit_length())
            if index < count:
                return decoder.unrank(index)
        return (0,) * size

    word = filler(residue)
    for _ in range(blocks):
        gap = modulo_choice(len(word) + 1, security, bits)
        left = conjugator(arm, security, bits)
        header = choose_header(s, width, bits)
        center = header + filler(width - len(header))
        slot = left + center + left[::-1]
        word = word[:gap] + slot + word[gap:]
    return word


def mirrored_certificate(s, candidate):
    """PPT scanner used in the rejection proof. Candidate consists of literal IDs."""
    if type(s) is not int or s < 15:
        raise ValueError("fixed K144 needs integer s >= 15")
    word = tuple(candidate)
    arm = s.bit_length() ** 2
    width = 2 * arm
    if len(word) != 36 * s or len(word) < 4 * arm:
        return False
    headers = [()]
    if width >= 622:
        headers.append(mixed_word())
    for t in range(15, min(s, 15 + width)):
        header = parameter_header(t)
        if len(header) <= width:
            headers.append(header)
    machine = SuffixMachine(dictionary(width))
    for i in range(len(word) - 4 * arm + 1):
        left = word[i:i + arm]
        if left[::-1] != word[i + 3 * arm:i + 4 * arm]:
            continue
        middle = word[i + arm:i + 3 * arm]
        for header in headers:
            if middle[:len(header)] != header:
                continue
            stack = ()
            for letter in middle[len(header):]:
                stack = machine.advance(stack, letter)
            if not stack:
                return True
    return False
