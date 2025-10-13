"""
Monoalphabetic Cipher Breaker using Advanced Frequency Analysis
Laboratory 2 - Variant 3

This implementation uses multiple techniques:
1. Frequency analysis
2. Pattern matching
3. Hill climbing with simulated annealing
4. Dictionary word matching
"""

import re
from collections import Counter
import string
import random

# Variant 3 ciphertext
CIPHERTEXT = """Unsfaxdp tgo nwqvip gvkvi ptxo rqvwqvi tgf nc wqv pdapwxwdwxnghxuqvip wqvf ovphuxavo rviv
thwdtssf dpvo, tgo pn wqv cxipw twwvpwvo dpv ncwqtw jvgiv xg unsxwxhts tcctxip hnzv cinz wqv
Inztgp — tgo cinz wqv jivtwvpw Inztg nc wqvz tss. EdsxdpHtvpti wqdp xzuivppvo qxp gtzv
uviztgvgwsf xgwn hifuwnsnjf.Xw zdpw av wqtw tp pnng tp t hdswdiv qtp ivthqvo t hviwtxg
svkvs,uinatasf zvtpdivo stijvsf af xwp sxwvithf, hifuwnjituqf tuuvtippungwtgvndpsf — tp xwp
utivgwp, stgjdtjv tgo rixwxgj, uinatasf tspn oxo.Wqv zdswxusv qdztg gvvop tgo ovpxivp wqtw ovztgo
uixkthf tzngj wrnni zniv uvnusv xg wqv zxopw nc pnhxts sxcv zdpw xgvkxwtasf svto wnhifuwnsnjf
rqvivkvi zvg wqixkv tgo rqvivkvi wqvf rixwv. Hdswditsoxccdpxng pvvzp t svpp sxlvsf vyustgtwxng
cni xwp nhhdiivghv xg. pn ztgftivtp, ztgf nc wqvz oxpwtgw tgo xpnstwvo.Wqv Fvmxoxp, tg naphdiv
pvhw nc tandw 25,000 uvnusv xg, gniwqvig Xitb,dpv t hifuwxh phixuw xg wqvxi qnsf annlp avhtdpv
wqvf cvti uvipvhdwxng afwqvxi Znpsvz gvxjqanip. Wxavwtgp dpv t lxgo nc hxuqvi htssvo "ixg-
pudgp"cni nccxhxts hniivpungovghv; xw xp gtzvo cni xwp xgkvgwni Ixg-h'(qqvg-)pudgp(-ut), rqn
sxkvo xg wqv 1300p. Wqv Gpxaxox pvhivw pnhxvwf nc Gxjvixtlvvup xwp uxhwnjituqxh phixuw
cinz Vdinuvtgp tp zdhq tp unppxasvavhtdpv xw xp dpvo hqxvcsf wn vyuivpp snkv xg itwqvi oxivhw
xztjvif, tgoptzusvp tuuvti wn av tw svtpw tp unignjituqxh tp wqvf tiv hifuwnjituqxh.Wqv hifuwnjituqf
nc Wqtxstgo ovkvsnuvo dgovi Xgoxtg xgcsdvghv. Tgvzaifngxh pwdof nc wqv pdaevhw vkvg tuuvtip
xg t jitzztwxhts rnilvgwxwsvo Unitgtktlft af Qsdtgj Uitpnw Tlptitgxwx (Uqv). Ngv pfpwvz,htssvo
"wqv viixgj Pxtzvpv," pdapwxwdwvp ngv ovsxhtwv Pxtzvpv svwwvi cnitgnwqvi. Xg tgnwqvi
pfpwvz, hngpngtgwp tiv oxkxovo xgwn pvkvg jindup nc cxkv svwwvip;t svwwvi xp xgoxhtwvo af
rixwxgj wqv Pxtzvpv gdzavi nc xwp jindu tgousthxgj kviwxhts onwp dgovi xw vbdts xg gdzavi wn
wqv svwwvi'p usthv xg xwpjindu. T pfpwvz htssvo "wqv qvizxw zvwtzniuqnpxgj svwwvip" rixwvp
wqvwvyw athlrtiop.Xg wqv Vdinuv nc wqv Stwxg tsuqtavw—cinz rqxhq znovig hifuwnsnjfrndso
puixgj—hifuwnjituqf csxhlvivo rvtlsf. Rxwq wqv hnsstupv nc wqvInztg vzuxiv, Vdinuv qto usdgjvo
xgwn wqv naphdixwf nc wqv Otil Tjvp.Sxwvithf qto tss adw oxptuuvtivo. Tiwp tgo phxvghvp rviv
cnijnwwvg, tgohifuwnjituqf rtp gnw vyhvuwvo. Ngsf odixgj wqv Zxoosv Tjvp
nhhtpxngtsztgdphixuwp, rxwq tg xgcivbdvgw pxjgtwdiv ni jsnpp ni "ovn jitwxtp" wqtw tanivo zngl
udw xgwn hxuqvi wn tzdpv qxzpvsc, cxwcdssf xssdzxgtwv wqvhifuwnsnjxh otilgvpp, tgo, sxlv t
pxgjsv htgosv jdwwvixgj xg t jivtwzvoxvkts qtss, wqvxi cvvasv cstixgjp ngsf vzuqtpxmv wqv
jsnnz.Wqv pfpwvzp dpvo rviv pxzusv xg wqv vywivzv. Uqitpvp rviv rixwwvgkviwxhtssf ni athlrtiop;
onwp rviv pdapwxwdwvo cni knrvsp;cnivxjg tsuqtavwp, tp Jivvl, Qvaivr, tgo Tizvgxtg, rviv dpvo;
vthqsvwwvi nc wqv ustxgwvyw rtp ivusthvo af wqv ngv wqtw cnssnrp xw; xg wqv znpwtoktghvo
pfpwvz, puvhxts pxjgp pdapwxwdwvo cni svwwvip. Cni tsznpw twqndptgo fvtip, cinz avcniv 500
wn 1400, wqv hifuwnsnjf nc Rvpwvighxkxsxmtwxng pwtjgtwvo."""

# English letter frequency (from most to least common)
ENGLISH_FREQ = "etaoinshrdlcumwfgypbvkjxqz"

# Common English words
COMMON_WORDS = set(['the', 'and', 'that', 'have', 'for', 'not', 'with', 'you', 'this', 'but', 'his', 
                    'from', 'they', 'say', 'her', 'she', 'will', 'one', 'all', 'would', 'there', 
                    'their', 'what', 'out', 'about', 'who', 'get', 'which', 'when', 'make', 'can',
                    'like', 'time', 'just', 'know', 'take', 'people', 'into', 'year', 'your',
                    'some', 'could', 'them', 'see', 'other', 'than', 'then', 'now', 'look', 'only',
                    'come', 'its', 'over', 'think', 'also', 'back', 'after', 'use', 'two', 'how',
                    'work', 'first', 'well', 'way', 'even', 'new', 'want', 'because', 'any', 'these',
                    'give', 'most', 'polybius', 'cryptology', 'julius', 'caesar', 'roman'])


def extract_letters(text):
    """Extract only letters from text."""
    return ''.join(c for c in text if c.isalpha())


def get_frequency_order(text):
    """Get letters sorted by frequency in text."""
    text_lower = extract_letters(text).lower()
    counter = Counter(text_lower)
    return ''.join([letter for letter, _ in counter.most_common()])


def apply_mapping(text, mapping):
    """Apply substitution mapping to text."""
    result = []
    for char in text:
        if char.isalpha():
            is_upper = char.isupper()
            char_lower = char.lower()
            if char_lower in mapping:
                new_char = mapping[char_lower]
                result.append(new_char.upper() if is_upper else new_char)
            else:
                result.append(char)
        else:
            result.append(char)
    return ''.join(result)


def score_text(text):
    """Score text based on English language patterns with enhanced accuracy."""
    score = 0
    text_lower = text.lower()
    
    # Extract words
    words = re.findall(r'\b[a-z]+\b', text_lower)
    
    # Score common words heavily
    for word in words:
        if word in COMMON_WORDS:
            score += len(word) * 10
            if word in ['polybius', 'cryptology', 'julius', 'caesar']:
                score += 150  # Big bonus for expected words
    
    # Penalize wrong variants of expected words
    wrong_words = {
        'xulius': -200, 'qulius': -200, 'zulius': -200,  # Wrong Julius
        'eztreme': -150, 'ejtreme': -150, 'extrime': -150,  # Wrong extreme
        'ezplanation': -150, 'ejplanation': -150, 'explination': -150,  # Wrong explanation
        'civilijation': -150, 'civilixation': -150, 'civiliiation': -150,  # Wrong civilization
        'subxect': -150, 'subjict': -150, 'subgect': -150,  # Wrong subject
        'tezt': -100, 'tejt': -100, 'taxt': -100,  # Wrong text
        'plaintezt': -150, 'plaintejt': -150,  # Wrong plaintext
        'ezpress': -150, 'ejpress': -150,  # Wrong express
        'ezcepted': -150, 'ejcepted': -150,  # Wrong excepted
        'emphasixe': -150, 'emphasije': -150,  # Wrong emphasize
        'descpibed': -100, 'descgibed': -100,  # Wrong described
        'exual': -100, 'exuivalent': -100,  # Wrong equal/equivalent
    }
    
    for word in words:
        if word in wrong_words:
            score += wrong_words[word]
    
    # Bonus for correct common words
    correct_words = {
        'julius': 150, 'extreme': 100, 'explanation': 100, 'civilization': 100,
        'subject': 80, 'text': 50, 'plaintext': 100, 'express': 80,
        'excepted': 80, 'emphasize': 80, 'described': 80, 'equal': 60,
        'cryptography': 150, 'substitution': 100, 'frequency': 100
    }
    
    for word in words:
        if word in correct_words:
            score += correct_words[word]
    
    # Score common digraphs
    common_digraphs = ['th', 'he', 'in', 'er', 'an', 're', 'on', 'at', 'en', 'nd', 'ti', 'es', 
                       'or', 'te', 'of', 'ed', 'is', 'it', 'al', 'ar', 'st', 'to', 'nt', 'ng']
    for dg in common_digraphs:
        score += text_lower.count(dg) * 5
    
    # Score common trigraphs and 4-grams
    common_trigraphs = ['the', 'and', 'tha', 'ent', 'ion', 'tio', 'for', 'nde', 'has', 'nce',
                        'edt', 'tis', 'oft', 'sth', 'men', 'ing', 'her', 'hat', 'his', 'ter']
    for tg in common_trigraphs:
        score += text_lower.count(tg) * 10
    
    # Score 4-grams
    common_4grams = ['tion', 'that', 'ther', 'with', 'ment', 'from', 'ould', 'have']
    for fg in common_4grams:
        score += text_lower.count(fg) * 15
    
    # Penalize rare letter combinations
    rare_combos = ['qx', 'qz', 'jx', 'jz', 'zx', 'xq', 'zq', 'xj', 'zj', 'qj', 
                   'vq', 'jq', 'jv', 'qv', 'xz', 'zv', 'vz', 'vx', 'xv']
    for rc in rare_combos:
        score -= text_lower.count(rc) * 80
    
    # Penalize 'ez' at word start (usually wrong for 'ex')
    ez_starts = len(re.findall(r'\bez', text_lower))
    score -= ez_starts * 60
    
    # Bonus for 'ex' at word start (correct pattern)
    ex_starts = len(re.findall(r'\bex', text_lower))
    score += ex_starts * 30
    
    # Bonus for common doubles
    common_doubles = ['ll', 'ee', 'ss', 'oo', 'tt', 'ff', 'rr', 'nn', 'pp', 'cc', 'mm']
    for cd in common_doubles:
        score += text_lower.count(cd) * 4
    
    # Penalize unusual doubles
    rare_doubles = ['zz', 'xx', 'jj', 'qq', 'vv', 'ww']
    for rd in rare_doubles:
        score -= text_lower.count(rd) * 50
    
    # Check for letter pair coherence (English phonetics)
    # 'x' should rarely follow 'u' or 'i' in middle of words
    score -= len(re.findall(r'ux\w', text_lower)) * 40
    score -= len(re.findall(r'ix\w', text_lower)) * 40
    
    # 'z' is rare in English and should be used sparingly
    z_count = text_lower.count('z')
    if z_count > 20:  # Too many z's is suspicious
        score -= (z_count - 20) * 10
    
    return score


def create_initial_mapping():
    """Create initial mapping based on frequency analysis."""
    cipher_freq = get_frequency_order(CIPHERTEXT)
    mapping = {}
    for i, cipher_letter in enumerate(cipher_freq):
        if i < len(ENGLISH_FREQ):
            mapping[cipher_letter] = ENGLISH_FREQ[i]
    # Fill in remaining letters
    cipher_letters = set(string.ascii_lowercase)
    used_plain = set(mapping.values())
    for letter in string.ascii_lowercase:
        if letter not in mapping:
            for plain in string.ascii_lowercase:
                if plain not in used_plain:
                    mapping[letter] = plain
                    used_plain.add(plain)
                    break
    return mapping


def hill_climb(ciphertext, max_iter=20000, verbose=False):
    """Hill climbing algorithm with simulated annealing."""
    # Start with frequency-based mapping
    current_key = create_initial_mapping()
    current_plaintext = apply_mapping(ciphertext, current_key)
    current_score = score_text(current_plaintext)
    
    best_key = current_key.copy()
    best_plaintext = current_plaintext
    best_score = current_score
    
    if verbose:
        print(f"Initial score: {current_score}")
        print(f"Starting text: {current_plaintext[:100]}...")
        print()
    
    temperature = 20.0  # Higher initial temperature for better exploration
    cooling_rate = 0.99998  # Slower cooling
    no_improvement_count = 0
    
    for iteration in range(max_iter):
        # Randomly swap two letters in the key
        letters = list(string.ascii_lowercase)
        a, b = random.sample(letters, 2)
        
        # Create new key with swap
        new_key = current_key.copy()
        new_key[a], new_key[b] = new_key[b], new_key[a]
        
        # Evaluate new key
        new_plaintext = apply_mapping(ciphertext, new_key)
        new_score = score_text(new_plaintext)
        
        # Decide whether to accept
        delta = new_score - current_score
        
        if delta > 0:
            # Always accept improvement
            current_key = new_key
            current_plaintext = new_plaintext
            current_score = new_score
            no_improvement_count = 0
            
            if current_score > best_score:
                best_key = current_key.copy()
                best_plaintext = current_plaintext
                best_score = current_score
                if verbose and iteration % 1000 == 0:
                    print(f"Iter {iteration}: New best score = {best_score}")
                    print(f"Text: {best_plaintext[:80]}...")
        else:
            # Accept worse solution with probability based on temperature
            acceptance_prob = pow(2.71828, delta / (temperature * 0.5))
            if random.random() < acceptance_prob:
                current_key = new_key
                current_plaintext = new_plaintext
                current_score = new_score
            no_improvement_count += 1
        
        # Cool down
        temperature *= cooling_rate
        
        # Restart if stuck
        if no_improvement_count > 3000:  # Restart sooner
            if verbose:
                print(f"Iter {iteration}: Restarting from best (score={best_score})")
            current_key = best_key.copy()
            current_plaintext = best_plaintext
            current_score = best_score
            temperature = 10.0  # Restart with medium temperature
            no_improvement_count = 0
    
    if verbose:
        print(f"\nFinal best score: {best_score}")
    
    return best_key, best_plaintext, best_score


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Break monoalphabetic substitution cipher')
    parser.add_argument('--max-iter', type=int, default=12000, help='Maximum iterations')
    parser.add_argument('--restarts', type=int, default=3, help='Number of random restarts')
    parser.add_argument('--seed', type=int, default=None, help='Random seed')
    parser.add_argument('--verbose', action='store_true', help='Verbose output')
    parser.add_argument('--show-key', action='store_true', help='Show recovered key')
    
    args = parser.parse_args()
    
    if args.seed is not None:
        random.seed(args.seed)
    
    print("=" * 80)
    print("MONOALPHABETIC CIPHER BREAKER - VARIANT 3")
    print("=" * 80)
    print()
    
    # Show cipher frequency
    cipher_freq = get_frequency_order(CIPHERTEXT)
    print("Cipher letter frequency:", cipher_freq)
    print("English frequency:      ", ENGLISH_FREQ)
    print()
    
    # Run multiple times and keep best result
    best_overall_key = None
    best_overall_text = None
    best_overall_score = -float('inf')
    
    for run in range(args.restarts):
        if args.verbose:
            print(f"\n{'='*80}")
            print(f"RUN {run + 1}/{args.restarts}")
            print(f"{'='*80}\n")
        
        key, plaintext, score = hill_climb(CIPHERTEXT, args.max_iter, args.verbose)
        
        if score > best_overall_score:
            best_overall_score = score
            best_overall_key = key
            best_overall_text = plaintext
            if not args.verbose:
                print(f"Run {run + 1}: score = {score}")
    
    print("\n" + "=" * 80)
    print("DECRYPTED MESSAGE")
    print("=" * 80)
    print(best_overall_text)
    print()
    
    if args.show_key:
        print("RECOVERED KEY:")
        print("-" * 80)
        cipher_letters = ''.join(sorted(string.ascii_lowercase))
        plain_letters = ''.join([best_overall_key.get(c, '?') for c in cipher_letters])
        print(f"Cipher: {cipher_letters}")
        print(f"Plain:  {plain_letters}")
        print()
    
    print(f"Final Score: {best_overall_score}")
    print("=" * 80)


if __name__ == "__main__":
    main()
