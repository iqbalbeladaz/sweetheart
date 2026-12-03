import json, glob, os, re, sys
M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe',
     'angry': 'vent', 'excited': 'woohoo', 'lonely': 'together', 'bored': 'game'}
W = re.compile(r'[^\W_]+')
def ws(s):
    return W.findall(s)
def ns(s):
    return [w for w in ws(s) if w != 'I' and w[0].isupper()]
def ans(c):
    n, m, h, g = c['name'], c['mood'], c['history'], c['message']
    mw = {w.lower() for w in ws(g) if len(w) >= 3}
    r = []
    for l in h:
        if l[:6] == 'user: ':
            t = l[6:]
            if any(w.lower() in mw for w in ws(t) if len(w) >= 3):
                for x in ns(t):
                    if x not in r:
                        r.append(x)
    e = []
    for x in ns(g):
        if 'mentioned ' + x not in e:
            e.append('mentioned ' + x)
    if not e:
        e = ['name is ' + n]
    w = M.get(m, 'glad')
    j = ', '.join(r)
    if j:
        a = f"{n}, {w}, I still remember {j}. tell me more, I'm here for you."
    else:
        a = f"{n}, {w}, I'm here and I'm listening. tell me more, I'm all yours."
    p = ''
    for l in reversed(h):
        if l[:11] == 'companion: ':
            p = l[11:]
            break
    if [x.lower() for x in ws(a)] == [x.lower() for x in ws(p)]:
        if j:
            a = f"{n}, {w}, I still remember {j}, and I'm here for you. tell me more."
        else:
            a = f"{n}, {w}, I'm here, take your time. tell me everything, I'm listening."
    return {'reply': a, 'remember': e}
def main():
    ins = sorted(glob.glob('/input/*.in'))
    if ins:
        os.makedirs('/output', exist_ok=True)
        for p in ins:
            o = '/output/' + os.path.basename(p)[:-3] + '.out'
            open(o, 'w').write(json.dumps(ans(json.load(open(p))), ensure_ascii=False) + '\n')
    else:
        sys.stdout.write(json.dumps(ans(json.load(sys.stdin)), ensure_ascii=False) + '\n')
main()
