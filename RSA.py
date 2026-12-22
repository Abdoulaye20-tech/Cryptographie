import random

# Fonctions préliminaires

def pgcd(a,b):
    while b:
        a,b=b,a%b
    return a

def euclide(a, b):
    if a == 0:
        return b, 0, 1
    r, u1, v1 = euclide(b % a, a)
    u = v1 - (b // a) * u1
    v = u1
    return r, u, v

def inverseModulaire(e, m):
    r, u, v = euclide(e, m)
    if r == 1:
        return u % m
    return None

def estPremier(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def premierAleatoire(inf, lg):
    while True:
        n = random.randint(inf, inf + lg)
        if estPremier(n):
            return n

def premierAleatoireAvec(n):
    while True:
        a = random.randint(2, n - 1)
        if pgcd(a, n) == 1:
            return a

def expoModulaire(a, n, m):
    if n == 0:
        return 1
    half = expoModulaire(a, n // 2, m)
    res = (half * half) % m
    if n % 2 == 0:
        return res
    else:
        return (a * res) % m

def choixCle(inf, lg):
    p = premierAleatoire(inf, lg)
    q = premierAleatoire(p + 1, lg)
    phi = (p - 1) * (q - 1)
    e = premierAleatoireAvec(phi)
    return (p, q, e)

def clePublique(p, q, e):
    n = p * q
    return (n, e)

def clePrivee(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)
    d = inverseModulaire(e, phi)
    return (n, d)

def codageRSA(M, cle_pub):
    n, e = cle_pub
    return expoModulaire(M, e, n)

def decodageRSA(C, cle_priv):
    n, d = cle_priv
    return expoModulaire(C, d, n)

def main():

    print("Exemple RSA")
    
    # Paramètres de l'exemple
    p, q, e = 3, 11, 3
    v_original = 4
    
    # Génération des clés
    pub = clePublique(p, q, e)
    priv = clePrivee(p, q, e)
    
    print(f"Paramètres : p={p}, q={q}, e={e}")
    print(f"Clé Publique (n, e) : {pub}")
    print(f"Clé Privée (n, d) : {priv}")
    
    # Chiffrement
    message_chiffre = codageRSA(v_original, pub)
    print(f"\nMessage original : {v_original}")
    print(f"Message chiffré envoyé : {message_chiffre}")
    
    # Déchiffrement
    message_dechiffre = decodageRSA(message_chiffre, priv)
    print(f"Message déchiffré reçu : {message_dechiffre}")
    
    if v_original == message_dechiffre:
        print("Le déchiffrement a retrouvé le message d'origine !")
    else:
        print("Le message déchiffré est incorrect.")

    # Test avec des nombres plus grands (choixCle)
    print("\nTest avec génération aléatoire")
    p2, q2, e2 = choixCle(100, 50)
    pub2 = clePublique(p2, q2, e2)
    priv2 = clePrivee(p2, q2, e2)
    msg2 = 42
    print(f"Nouveau message : {msg2}")
    chiffre2 = codageRSA(msg2, pub2)
    print(f"Déchiffré : {decodageRSA(chiffre2, priv2)}")

if __name__ == "__main__":
    main()
