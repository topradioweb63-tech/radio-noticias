
import urllib.request, xml.etree.ElementTree as ET, re, html, os

def limpar(texto):
  texto = html.unescape(texto or "")
  texto = re.sub("<[^>]+>", " ", texto)
  texto = re.sub(r"https?://\S+", " ", texto)
  texto = re.sub(r"\s+", " ", texto).strip()
  texto = texto.replace("g1", "").replace("G1", "").strip()
  return texto

urls = ["https://g1.globo.com/rss/g1/mato-grosso/"]
noticias = []
for url in urls:
  try:
    data = urllib.request.urlopen(url, timeout=15).read()
    root = ET.fromstring(data)
    for item in root.findall(".//item")[:2]:
      titulo = limpar(item.findtext("title"))
      resumo = limpar(item.findtext("description"))
      if titulo:
        noticias.append(titulo + ". " + resumo)
  except Exception as e:
    print("erro", e)

if noticias:
  texto_final = texto_final = "Top Radio Web Informa. Fonte: G1. " + " ".join(noticias[:2])
palavras = texto_final.split()
texto_final = " ".join(palavras[:130])
  ultimo = ""
  if os.path.exists("ultima.txt"):
    ultimo = open("ultima.txt", encoding="utf-8").read()
  if texto_final != ultimo:
    open("noticia_para_ler.txt", "w", encoding="utf-8").write(texto_final)
    open("ultima.txt", "w", encoding="utf-8").write(texto_final)
    print("NOVA NOTICIA PRONTA")
  else:
    print("Sem noticia nova, esperando...")
else:
  print("Nenhuma noticia encontrada")
