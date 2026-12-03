"""O símbolo do autor, a pirâmide vista de cima, e os ícones do site que saem dele.

Uso
    python3 ferramentas/simbolo.py

O desenho é o que o autor já usa para assinar os seus materiais, com a mesma geometria do arquivo que ele publica.
O gerador do site põe o símbolo em linha, pela função svg(), no selo da faixa do Modo, no sinal de fim dos textos,
na capa da Ciência e no alto da página Sobre. Os cartões de compartilhamento usam o mesmo desenho.
Este script grava em site/simbolo/ o favicon em SVG e em ICO e o ícone de tela inicial, que o gerador copia para a raiz
de docs/. Rodar de novo só quando o desenho ou as cores mudarem. Acréscimo de 03/12/2026, por ordem do autor.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "site" / "simbolo"

# A pirâmide vista de cima, numa caixa de 1000 por 1000. As arestas em catavento, as pontas chanfradas e o corte numa das faces.
PATH_D = ("M100.3,600.0 L400.0,899.7 L400.0,600.0 Z M949.2,550.8 L749.4,550.8 L549.5,750.6 L549.5,950.3 Z "
          "M696.7,550.6 L549.7,550.6 L549.5,697.7 Z M600.0,100.3 L600.0,399.7 L899.5,399.7 Z "
          "M449.7,50.1 L50.1,449.9 L449.9,449.9 Z M500.0,0.2 L500.0,499.8 L0.2,500.0 L50.1,549.9 L450.1,549.7 "
          "L450.3,950.1 L499.8,999.6 L499.8,500.0 L999.6,499.8 L949.7,449.9 L549.9,450.1 L549.9,50.1 Z")

# Cores do favicon. A tinta e o papel do tema claro do site, como um selo em tinta preta.
TINTA = "#211c17"
PAPEL = "#faf6ef"


def svg(tamanho=24, classe="", rotulo=None):
    """O símbolo em linha, na cor do texto em volta. Sem rótulo, fica escondido do leitor de tela."""
    c = f' class="{classe}"' if classe else ""
    a = f' role="img" aria-label="{rotulo}"' if rotulo else ' aria-hidden="true" focusable="false"'
    return (f'<svg{c} viewBox="0 0 1000 1000" width="{tamanho}" height="{tamanho}"{a}>'
            f'<path fill="currentColor" d="{PATH_D}"/></svg>')


def poligonos():
    """Os seis polígonos do desenho. Todos são de linha reta e nenhum fica dentro de outro."""
    lista = []
    for parte in re.findall(r"M([^MZ]+)Z", PATH_D):
        pontos = [tuple(float(n) for n in p.split(",")) for p in re.findall(r"-?[\d.]+,-?[\d.]+", parte)]
        lista.append(pontos)
    return lista


def favicon_svg(proporcao=0.76):
    margem = round(1000 * (1 - proporcao) / 2, 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">'
            f'<rect width="1000" height="1000" fill="{TINTA}"/>'
            f'<g transform="translate({margem} {margem}) scale({proporcao})"><path fill="{PAPEL}" d="{PATH_D}"/></g></svg>\n')


def quadro(tamanho, proporcao):
    """O selo em tinta com a pirâmide em papel, desenhado oito vezes maior e reduzido, para a borda sair suave."""
    from PIL import Image, ImageDraw
    k = 8
    lado = tamanho * k
    img = Image.new("RGB", (lado, lado), TINTA)
    d = ImageDraw.Draw(img)
    escala = lado * proporcao / 1000
    margem = lado * (1 - proporcao) / 2
    for pol in poligonos():
        d.polygon([(margem + x * escala, margem + y * escala) for x, y in pol], fill=PAPEL)
    return img.resize((tamanho, tamanho), Image.Resampling.LANCZOS)


def main():
    SAIDA.mkdir(parents=True, exist_ok=True)
    (SAIDA / "favicon.svg").write_text(favicon_svg(), encoding="utf-8")
    # Nos tamanhos menores a pirâmide ocupa mais do quadro, para os cortes não sumirem.
    tamanhos = [(16, 0.88), (32, 0.82), (48, 0.78)]
    imagens = [quadro(t, p) for t, p in tamanhos]
    imagens[-1].save(SAIDA / "favicon.ico", format="ICO", sizes=[(t, t) for t, _ in tamanhos], append_images=imagens[:-1])
    quadro(180, 0.70).save(SAIDA / "apple-touch-icon.png", optimize=True)
    for arq in sorted(SAIDA.iterdir()):
        print(f"{arq.name}  {arq.stat().st_size} bytes")


if __name__ == "__main__":
    main()
