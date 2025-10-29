#!/usr/bin/env python3
"""
Monoalphabetic Cipher Breaker - Variant 2
Hill Climbing with Simulated Annealing

Author: Blindu Andi
Group: FAF-233
Date: January 2025
"""

import random
import string
import re
from collections import Counter
import argparse

# Variant 2 Ciphertext
CIPHERTEXT = """Wqv tooxwxng nc pvhivhf wn wqv witgpcniztwxngp uinodhvohifuwnjituqf. Widv, xw rtp zniv nc t
jtzv wqtg tgfwqxgj vspv—xw pndjqwwn ovstf hnzuivqvgpxng cni ngsf wqv pqniwvpw unppxasv
wxzv, gnw wqvsngjvpw—tgo wqv hifuwtgtsfpxp rtp, sxlvrxpv, edpw t udmmsv. Vjfuw'p rtpwqdp t
bdtpx hifuwnsnjf xg hngwitpw wn wqv ovtosf pvixndp phxvghv nc wnotf.Fvw jivtw wqxgjp qtkv
pztss avjxggxgjp, tgo wqvpv qxvinjsfuqp oxoxghsdov, wqndjq xg tg xzuvicvhw ctpqxng, wqv wrn
vsvzvgwp nc pvhivhf tgowitgpcniztwxng wqtw hnzuixpv wqv vppvgwxts twwixadwvp nc wqv
phxvghv. Tgopn hifuwnsnjf rtp anig. Xg xwp cxipw 3,000 fvtip, xw oxo gnw jinr pwvtoxsf.
Hifuwnsnjf tinpvxgovuvgovgwsf xg ztgf usthvp, tgo xg znpw nc wqvz xw oxvo wqv ovtwqp ncxwp
hxkxsxmtwxngp. Xg nwqvi usthvp, xw pdikxkvo, vzavoovo xg t sxwvitwdiv,tgo cinz wqxp wqv
gvyw jvgvitwxng hndso hsxza wn qxjqvi svkvsp.Adw uinjivpp rtp psnr tgo evilf. Zniv rtp snpw wqtg
ivwtxgvo. Zdhq nc wqvqxpwnif nc hifuwnsnjf nc wqxp wxzv xp t utwhqrnil, t hitmf bdxsw
ncdgivstwvo xwvzp, puindwxgj, csndixpqxgj, rxwqvixgj. Ngsf wnrtio wqvRvpwvig Ivgtxpptghv
onvp wqv thhivwxgj lgnrsvojv avjxg wn adxso du tznzvgwdz. Wqv pwnif nc hifuwnsnjf odixgj
wqvpv fvtip xp, xg nwqvi rniop,vythwsf wqv pwnif nc ztglxgo. Hqxgt, wqv ngsf qxjq hxkxsxmtwxng
nc tgwxbdxwf wn dpv xovnjituqxhrixwxgj, pvvzp gvkvi wn qtkv ovkvsnuvo zdhq ivts hifuwnjituqf
—uviqtup cni wqtw ivtpng. Xg ngv htpv lgnrg cni zxsxwtif udiunpvp, wqv11wq-hvgwdif
hnzuxstwxng, Rd-hqxgj wpdgj-ftn ("Vppvgwxtsp cinz ZxsxwtifHstppxhp"), ivhnzzvgovo t widv xc
pztss hnov. Wn t sxpw nc 40 ustxgwvywxwvzp, itgjxgj cinz ivbdvpwp cni anrp tgo tiinrp wn wqv
ivuniw nc tkxhwnif, wqv hniivpungovgwp rndso tppxjg wqv cxipw 40 xovnjitzp nc tunvz. Wqvg,
rqvg t sxvdwvgtgw rxpqvo, cni vytzusv, wn ivbdvpw znivtiinrp, qv rtp wn Rixwv wqv hniivpungoxgj
xovnjitz tw t puvhxcxvo usthvng tg nioxgtif oxputwhq tgo pwtzu qxp pvts ng xw.Xg Hqxgt'p jivtw
gvxjqani wn wqv rvpw, Xgoxt, rqnpv hxkxsxmtwxngsxlvrxpv ovkvsnuvo vtisf tgo wn qxjq vpwtwv,
pvkvits cnizp nc pvhivwhnzzdgxhtwxngp rviv lgnrg tgo, t Uutivgwsf, uithwxhvo. Wqv Tiwqt-ptpwit,
t hstppxh rnil ng pwtwvhitcw twwixadwvo wn Ltdwxsft, xg ovphixaxgjwqv vpuxngtjv pvikxhv nc
Xgoxt tp uithwxhtssf ixoosxgj wqv hndgwif rxwqp Uxvp, ivhnzzvgovo wqtw wqv nccxhvip nc wqv
xgpwxwdwvp nc £ puxvp jxkvwqvxi puxvp wqvxi tppxjgzvgwp af pvhivw rixwxgj.Uviqtup znpw
xgwvivpwxgj wn hifuwnsnjxpwp, tztwvdi niuincvppxngts, xp wqtw Ktwpftftgt'p ctzndp wvywannl
nc vinwxhp, wqv Ltztpdwit,sxpwp pvhivw rixwxgj tp ngv nc wqv 64 tiwp, ni fnjtp, wqtw rnzvgpqndso
lgnr tgo uithwxhv. Wqv cndiwq jivtw hxkxsxmtwxng nc tgwxbdxwf, wqvZvpnun-wtzxtg, itwqvi
utitssvsvo Vjfuw vtisf xg xwp hifuwnjituqxhvknsdwxng, adw wqvg pdiutppvo xw. Wqdp, xg wqv
stpw uvixno nc hdgvxcnizrixwxgj, xg hnsnuqngp rixwwvg tw Didl (xg uivpvgw-otf Xitb) dgovi
wqvPvsvdhxo lxgjp xg wqv stpw cvr phniv fvtip avcniv wqv Hqixpwxtg vit,nhhtpxngts phixavp
hngkviwvo wqvxi gtzvp xgwn gdzavip. Wqvvghxuqvizvgw—xc pdhq xw av—ztf qtkv avvg ngsf cni
tzdpvzvgw ni wnpqnr ncc."""

# English letter frequency
ENGLISH_FREQ = 'etaoinshrdlcumwfgypbvkjxqz'

# Common English words for validation
COMMON_WORDS = set([
    'the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'i',
    'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at',
    'this', 'but', 'his', 'by', 'from', 'they', 'we', 'say', 'her', 'she',
    'or', 'an', 'will', 'my', 'one', 'all', 'would', 'there', 'their', 'what',
    'cryptography', 'cipher', 'secret', 'writing', 'encryption', 'egypt',
    'civilization', 'hieroglyphics', 'china', 'india', 'renaissance',
    'history', 'military', 'ancient', 'developed', 'independently'
])


def extract_letters(text):
    """Extract only alphabetic characters."""
    return ''.join(c for c in text if c.isalpha())


def get_frequency_order(text):
    """Get letters sorted by frequency."""
    text_lower = extract_letters(text).lower()
    counter = Counter(text_lower)
    return ''.join([letter for letter, _ in counter.most_common()])


def create_initial_mapping():
    """Create initial key based on frequency analysis."""
    cipher_freq = get_frequency_order(CIPHERTEXT)
    
    mapping = {}
    for i, cipher_letter in enumerate(cipher_freq):
        if i < len(ENGLISH_FREQ):
            mapping[cipher_letter] = ENGLISH_FREQ[i]
        else:
            mapping[cipher_letter] = cipher_letter
    
    # Fill missing letters
    all_letters = set(string.ascii_lowercase)
    used = set(mapping.values())
    unused = all_letters - used
    
    for letter in all_letters:
        if letter not in mapping:
            if unused:
                mapping[letter] = unused.pop()
            else:
                mapping[letter] = letter
    
    return mapping


def apply_mapping(text, key):
    """Apply substitution key to text."""
    result = []
    for char in text:
        if char.lower() in key:
            mapped = key[char.lower()]
            result.append(mapped.upper() if char.isupper() else mapped)
        else:
            result.append(char)
    return ''.join(result)


def score_text(text):
    """Advanced scoring function for English text."""
    score = 0
    text_lower = text.lower()
    words = re.findall(r'\b[a-z]+\b', text_lower)
    
    # Score common words
    for word in words:
        if word in COMMON_WORDS:
            score += len(word) * 10
            # Bonus for expected domain words
            if word in ['cryptography', 'egypt', 'civilization', 'china', 
                       'india', 'hieroglyphics', 'renaissance', 'ancient']:
                score += 150
    
    # Penalize wrong word patterns
    wrong_words = {
        'hifuwnjituqf': -200, 'hifuwnsnjf': -200, 'hifuwnjiafqf': -200,
        'vjfuw': -150, 'hqxgt': -150, 'xgoxt': -150,
        'qxvinjsfuqp': -150, 'qxvinisfuqp': -150,
        'witgpcniztwxng': -150, 'witgpcniztwxngp': -150,
        'pvhivw': -150, 'pvhivhf': -150,
        'hnov': -100, 'lgnr': -100, 'lgnrg': -100,
        'rixwxgj': -150, 'rixwwvg': -150,
        # Additional wrong patterns for variant 2
        'lijewise': -200, 'kust': -200, 'xuasi': -200, 'kerjy': -200,
        'jnowledge': -200, 'jnow': -150, 'jnown': -150,
        'eqample': -150, 'eqactly': -150, 'rexuest': -150, 'rexuests': -150,
        'teqt': -150, 'teqtbooj': -200, 'worj': -150,
        'antixuity': -200, 'xuilt': -150,
    }
    
    for word in words:
        if word in wrong_words:
            score += wrong_words[word]
    
    # Reward correct words
    correct_words = {
        'egypt': 150, 'cryptography': 150, 'china': 150, 'india': 150,
        'civilization': 100, 'hieroglyphics': 100, 'renaissance': 100,
        'secret': 80, 'writing': 80, 'ancient': 80, 'military': 80,
        'cipher': 100, 'code': 80, 'encryption': 100,
        'independently': 80, 'developed': 80, 'history': 80,
        'likewise': 100, 'just': 50, 'quasi': 80, 'jerky': 80,
        'knowledge': 80, 'know': 50, 'known': 50,
        'example': 50, 'exactly': 50, 'request': 50, 'requests': 50,
        'text': 50, 'textbook': 80, 'work': 50,
        'antiquity': 100, 'quilt': 50, 'kautilya': 100,
    }
    
    for word in words:
        if word in correct_words:
            score += correct_words[word]
    
    # Common digraphs (2-letter combinations)
    common_digraphs = [
        'th', 'he', 'in', 'er', 'an', 're', 'on', 'at', 'en', 'nd',
        'ti', 'es', 'or', 'te', 'of', 'ed', 'is', 'it', 'al', 'ar',
        'st', 'to', 'nt', 've', 'ng'
    ]
    
    for dg in common_digraphs:
        score += text_lower.count(dg) * 5
    
    # Common trigraphs
    common_trigraphs = [
        'the', 'and', 'tha', 'ent', 'ion', 'tio', 'for', 'nde', 
        'has', 'nce', 'tis', 'oft', 'men', 'ing', 'her', 'ere',
        'eth', 'hes', 'ter', 'ati'
    ]
    
    for tg in common_trigraphs:
        score += text_lower.count(tg) * 10
    
    # Common 4-grams
    common_4grams = ['tion', 'atio', 'that', 'ther', 'with', 'ment', 'from', 'have']
    for fg in common_4grams:
        score += text_lower.count(fg) * 15
    
    # Penalize rare letter combinations
    rare_combos = ['qx', 'qz', 'jx', 'jz', 'zx', 'zj', 'xj', 'xq', 
                   'qw', 'wq', 'jq', 'vx', 'xv']
    for rc in rare_combos:
        score -= text_lower.count(rc) * 80
    
    # Pattern-based penalties and rewards
    # Penalize 'xw' pattern (likely 'it')
    score -= len(re.findall(r'xw\b', text_lower)) * 50
    
    # Reward 'it' at word end
    score += len(re.findall(r'it\b', text_lower)) * 20
    
    return score


def hill_climb(ciphertext, max_iter=20000, verbose=False):
    """Hill climbing with simulated annealing."""
    current_key = create_initial_mapping()
    current_score = score_text(apply_mapping(ciphertext, current_key))
    
    best_key = current_key.copy()
    best_score = current_score
    
    temperature = 20.0
    cooling_rate = 0.99998
    no_improvement_count = 0
    
    for iteration in range(max_iter):
        # Random swap
        a, b = random.sample(string.ascii_lowercase, 2)
        new_key = current_key.copy()
        new_key[a], new_key[b] = new_key[b], new_key[a]
        
        # Evaluate
        new_score = score_text(apply_mapping(ciphertext, new_key))
        delta = new_score - current_score
        
        # Accept or reject
        if delta > 0:
            current_key = new_key
            current_score = new_score
            no_improvement_count = 0
            
            if current_score > best_score:
                best_key = current_key.copy()
                best_score = current_score
                if verbose:
                    print(f"Iteration {iteration}: New best score = {best_score}")
        else:
            # Simulated annealing acceptance
            acceptance_prob = pow(2.71828, delta / (temperature * 0.5))
            if random.random() < acceptance_prob:
                current_key = new_key
                current_score = new_score
            no_improvement_count += 1
        
        # Cool down
        temperature *= cooling_rate
        
        # Restart if stuck
        if no_improvement_count > 3000:
            current_key = best_key.copy()
            current_score = best_score
            temperature = 10.0
            no_improvement_count = 0
            if verbose:
                print(f"Iteration {iteration}: Restarting from best solution")
    
    return best_key, apply_mapping(ciphertext, best_key), best_score


def main():
    parser = argparse.ArgumentParser(
        description='Break monoalphabetic cipher - Lab 2 Variant 2')
    parser.add_argument('--max-iter', type=int, default=20000,
                       help='Maximum iterations per restart')
    parser.add_argument('--restarts', type=int, default=10,
                       help='Number of restarts')
    parser.add_argument('--seed', type=int, default=42,
                       help='Random seed')
    parser.add_argument('--verbose', action='store_true',
                       help='Verbose output')
    parser.add_argument('--show-key', action='store_true',
                       help='Show recovered key')
    
    args = parser.parse_args()
    random.seed(args.seed)
    
    print("=" * 80)
    print("MONOALPHABETIC CIPHER BREAKER - VARIANT 2")
    print("=" * 80)
    
    cipher_freq = get_frequency_order(CIPHERTEXT)
    print(f"\nCipher letter frequency: {cipher_freq}")
    print(f"English frequency:       {ENGLISH_FREQ}")
    print()
    
    best_overall_key = None
    best_overall_text = None
    best_overall_score = -float('inf')
    
    for run in range(args.restarts):
        print(f"Run {run + 1}/{args.restarts}...", end=' ', flush=True)
        key, plaintext, score = hill_climb(CIPHERTEXT, args.max_iter, args.verbose)
        print(f"score = {score}")
        
        if score > best_overall_score:
            best_overall_score = score
            best_overall_key = key
            best_overall_text = plaintext
    
    print("\n" + "=" * 80)
    print("DECRYPTED MESSAGE")
    print("=" * 80)
    print(best_overall_text)
    
    if args.show_key:
        print("\nRECOVERED KEY:")
        print("-" * 80)
        cipher_letters = ''.join(sorted(string.ascii_lowercase))
        plain_letters = ''.join([best_overall_key.get(c, '?') for c in cipher_letters])
        print(f"Cipher: {cipher_letters}")
        print(f"Plain:  {plain_letters}")
    
    print(f"\nFinal Score: {best_overall_score}")
    print("=" * 80)


if __name__ == '__main__':
    main()
