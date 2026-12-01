import random

random.seed(42)

def block1():
    print("=== БЛОК 1: Байєсівське оновлення (WAF/IDS) ===")
    N_list = [100, 1000, 10000, 100000, 1000000]
    p_A_exact = 0.90 * 0.01 + 0.08 * 0.25 + 0.02 * 0.90
    p_H3_given_A_exact = (0.02 * 0.90) / p_A_exact

    for N in N_list:
        m_A = 0
        m_H1_A = 0
        m_H2_A = 0
        m_H3_A = 0
        for _ in range(N):
            r = random.random()
            if r < 0.90:
                h = 1
                is_A = random.random() < 0.01
            elif r < 0.98:
                h = 2
                is_A = random.random() < 0.25
            else:
                h = 3
                is_A = random.random() < 0.90
            if is_A:
                m_A += 1
                if h == 1: m_H1_A += 1
                elif h == 2: m_H2_A += 1
                else: m_H3_A += 1
        w_A = m_A / N
        w_H3_A = m_H3_A / m_A if m_A else 0
        err = abs(w_H3_A - p_H3_given_A_exact)
        print(f"N={N:<7} | W(A)={w_A:.4f} | W(H3|A)={w_H3_A:.4f} | Похибка={err:.4f}")

def block2():
    print("\n=== БЛОК 2 (Варіант 2: Точність аналізатора SAST) ===")
    N2 = 100000
    m_A = 0
    m_H1_A = 0
    m_H2_A = 0
    for _ in range(N2):
        is_H1 = random.random() < 0.05
        is_A = random.random() < (0.90 if is_H1 else 0.02)
        if is_A:
            m_A += 1
            if is_H1: m_H1_A += 1
            else: m_H2_A += 1

    p_A_2 = 0.05 * 0.90 + 0.95 * 0.02
    p_H1_A_2 = (0.05 * 0.90) / p_A_2
    p_H2_A_2 = (0.95 * 0.02) / p_A_2
    w_A_2 = m_A / N2
    w_H1_A_2 = m_H1_A / m_A
    w_H2_A_2 = m_H2_A / m_A

    print(f"P(A)    : Стат={w_A_2:.4f}, Точна={p_A_2:.4f}, Похибка={abs(w_A_2 - p_A_2):.4f}")
    print(f"P(H1|A) : Стат={w_H1_A_2:.4f}, Точна={p_H1_A_2:.4f}, Похибка={abs(w_H1_A_2 - p_H1_A_2):.4f}")
    print(f"P(H2|A) : Стат={w_H2_A_2:.4f}, Точна={p_H2_A_2:.4f}, Похибка={abs(w_H2_A_2 - p_H2_A_2):.4f}")

def block3():
    print("\n=== БЛОК 3: Наївний байєсівський класифікатор (Naive Bayes) ===")
    N3 = 10000
    p_spam, p_ham = 0.30, 0.70
    pw1_spam, pw2_spam = 0.80, 0.60
    pw1_ham, pw2_ham = 0.05, 0.10

    tp = fp = tn = fn = 0
    for _ in range(N3):
        is_spam = random.random() < p_spam
        if is_spam:
            x1 = 1 if random.random() < pw1_spam else 0
            x2 = 1 if random.random() < pw2_spam else 0
        else:
            x1 = 1 if random.random() < pw1_ham else 0
            x2 = 1 if random.random() < pw2_ham else 0

        s_score = p_spam * (pw1_spam if x1 else 1 - pw1_spam) * (pw2_spam if x2 else 1 - pw2_spam)
        h_score = p_ham * (pw1_ham if x1 else 1 - pw1_ham) * (pw2_ham if x2 else 1 - pw2_ham)
        pred_spam = s_score > h_score

        if is_spam and pred_spam: tp += 1
        elif not is_spam and pred_spam: fp += 1
        elif not is_spam and not pred_spam: tn += 1
        else: fn += 1

    acc = (tp + tn) / N3
    prec = tp / (tp + fp)
    rec = tp / (tp + fn)
    f1 = 2 * prec * rec / (prec + rec)

    print(f"Confusion Matrix: TP={tp}, FP={fp}, TN={tn}, FN={fn}")
    print(f"Accuracy={acc:.4f} | Precision={prec:.4f} | Recall={rec:.4f} | F1={f1:.4f}")

def block4():
    print("\n=== БЛОК 4 (Варіант 2: Локалізація дефекту) ===")
    N4 = 100000
    m_A4 = 0
    m_H1_A4 = 0
    m_H2_A4 = 0
    m_H3_A4 = 0
    for _ in range(N4):
        r = random.random()
        if r < 0.60:
            h = 1
            is_A = random.random() < 0.20
        elif r < 0.90:
            h = 2
            is_A = random.random() < 0.70
        else:
            h = 3
            is_A = random.random() < 0.90
        if is_A:
            m_A4 += 1
            if h == 1: m_H1_A4 += 1
            elif h == 2: m_H2_A4 += 1
            else: m_H3_A4 += 1

    p_A4 = 0.60 * 0.20 + 0.30 * 0.70 + 0.10 * 0.90
    p_H1_A4 = 0.12 / p_A4
    p_H2_A4 = 0.21 / p_A4
    p_H3_A4 = 0.09 / p_A4
    w_A4 = m_A4 / N4
    w_H1_A4 = m_H1_A4 / m_A4
    w_H2_A4 = m_H2_A4 / m_A4
    w_H3_A4 = m_H3_A4 / m_A4

    print(f"P(A)    : Стат={w_A4:.4f}, Точна={p_A4:.4f}, Похибка={abs(w_A4 - p_A4):.4f}")
    print(f"P(H1|A) : Стат={w_H1_A4:.4f}, Точна={p_H1_A4:.4f}, Похибка={abs(w_H1_A4 - p_H1_A4):.4f}")
    print(f"P(H2|A) : Стат={w_H2_A4:.4f}, Точна={p_H2_A4:.4f}, Похибка={abs(w_H2_A4 - p_H2_A4):.4f}")
    print(f"P(H3|A) : Стат={w_H3_A4:.4f}, Точна={p_H3_A4:.4f}, Похибка={abs(w_H3_A4 - p_H3_A4):.4f}")

if __name__ == "__main__":
    block1()
    block2()
    block3()
    block4()
