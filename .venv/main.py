import dns.resolver
import sys

resolver = dns.resolver.Resolver()

try:
        alvo = sys.argv[1]
        wordlist = sys.argv[2]
        tipo = sys.argv[3]
except IndexError:
        print("Uso: python3 script.py <dominio> <wordlist> <tipo>")
        sys.exit(1)

try:
        with open(wordlist,"r") as arq:
                lista_sub = arq.read().splitlines()
except FileNotFoundError:
        print("Erro ao encontrar wordlist")
        sys.exit(1)

for sub in lista_subs:
        try:
                sub_alvo = "{}.{}".format(sub, alvo)
                resultados = resolver.resolve(sub_alvo, tipo)
                for resultado in resultados:
                        print("{} ---> {}".format(sub_alvo, resultado))
        except(dns.resolver.NXDOMAIN,dns.resolver.NoAnswer):
                pass
        except Exception as e:
                pass

print("\nscan concluido =)")