# Código que teste se o site Pudim está acessível pelo computador.

import urllib
import urllib.request

try:
    site = urllib.request.urlopen("http://www.uol.com.br")
except urllib.error.URLError:
    print("Erro")
else:
    print(site.read())