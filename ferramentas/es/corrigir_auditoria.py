"""Correções da versão hispânica pela auditoria editorial de 08/12/2026.

Aplica trocas fixas na memória de tradução espanhola (traducao/es/saida/*.jsonl), só no campo es.
Pode rodar mais de uma vez, porque cada troca só acha o texto antigo. Depois, rodar gerar_es.py.
Uso: python3 ferramentas/es/corrigir_auditoria.py
"""
import json, re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "traducao" / "es" / "saida"

# Títulos dos problemas. Cada problema tem um título só, igual no índice, na página, nas saídas e nos dados estruturados.
TITULOS = {
    "La moneda del servicio perdió poder adquisitivo. ¿Eso está permitido?": [
        "La moneda del servicio empezó a comprar menos. ¿Eso está permitido?",
        "La moneda del servicio pasó a comprar menos. ¿Eso está permitido?"],
    "La tienda en línea oculta qué vendedor pagó para aparecer y cuál es confiable. ¿Eso cuenta?": [
        "La tienda en línea esconde quién pagó y quién es confiable. ¿Eso cuenta?",
        "La tienda virtual oculta quién paga y quién es confiable. ¿Eso cuenta?",
        "La tienda en línea esconde quién paga y quién es confiable. ¿Eso cuenta?"],
    "Mi alcance cayó o me sancionaron en una red social. ¿Tengo algo que pedir?": [
        "Mi alcance cayó o me castigaron en una red social. ¿Tengo algo que pedir?"],
    "Mi cuenta fue bloqueada o baneada. ¿Y lo que compré?": [
        "Mi cuenta fue bloqueada o suspendida. ¿Y lo que compré?"],
    "El servicio exige un programa que se ejecuta en mi dispositivo. ¿Puedo cuestionarlo?": [
        "El servicio exige un programa que se ejecuta en mi equipo. ¿Puedo cuestionarlo?",
        "El servicio exige un programa que corre en mi dispositivo. ¿Puedo cuestionarlo?"],
    "Trabajo con una aplicación y la regla cambió. ¿Tengo algo que pedir?": [
        "Trabajo por aplicación y la regla cambió. ¿Tengo algo que pedir?",
        "Trabajo por aplicación, y la regla cambió. ¿Tengo algo que pedir?"],
    "Me quitaron de la cuenta un ítem que recibí de regalo. ¿Y ahora?": [
        "Un ítem que recibí de regalo fue retirado de mi cuenta. ¿Y ahora?"],
    "Reclamo y la respuesta nunca resuelve nada. ¿Qué hago?": [
        "Reclamo, y la respuesta nunca resuelve nada. ¿Qué hago?"],
    "El servicio empeoró y el precio sigue igual. ¿Puedo reclamar?": [
        "El servicio empeoró, y el precio sigue igual. ¿Puedo reclamar?",
        "El servicio empeoró y el precio sigue siendo el mismo. ¿Puedo reclamar?"],
    "Pagué caro por algo exclusivo y volvió más barato. ¿Pueden hacer eso?": [
        "Pagué caro por algo exclusivo, y volvió más barato. ¿Pueden hacer eso?",
        "Pagué caro por algo exclusivo, y volvió más barato. ¿Eso se puede?",
        "Pagué caro por algo exclusivo, y volvió más barato. ¿Se vale?"],
    "Lo que compré cambió con una actualización. ¿Y ahora?": [
        "Lo que compré cambió en una actualización. ¿Y ahora?"],
    "Le pasó a mucha gente. ¿Se puede resolver de una sola vez?": [
        "Le pasó a mucha gente. ¿Se puede resolver de una vez?"],
    "Mi hijo o mi hija gastó dinero en un juego. ¿Qué dice la ley?": [
        "Mi hijo o mi hija gastó en un juego. ¿Qué dice la ley?"],
    "Confié en quien la aplicación me mostró, y no era quien parecía. ¿La plataforma responde?": [
        "Confié en quien la aplicación me mostró, y no era quien parecía. ¿Responde la plataforma?"],
    "Lo que anunciaron no es lo que recibí. ¿Y ahora?": [
        "Lo que se anunció no es lo que recibí. ¿Y ahora?"],
    "Los registros los tiene la empresa. ¿Cómo pruebo lo que pasó?": [
        "Los registros están en manos de la empresa. ¿Cómo pruebo lo que pasó?"],
    "Mi hijo o mi hija entró a un servicio solo para adultos. ¿Qué dice la ley?": [
        "Mi hijo o mi hija entró en un servicio solo para adultos. ¿Qué dice la ley?"],
    "Vendo en una plataforma. ¿La ley del consumidor me protege?": [
        "Vendo en una plataforma. ¿Me protege la ley del consumidor?"],
}

# Trocas de texto, na ordem. (padrão, troca), com regex.
TROCAS = [
    # Rodapé e texto integral. A edição espanhola traduz, e não transcreve.
    (r"Todo texto entre comillas es transcripción literal, con la página indicada\.",
     "Las citas de la tesis aparecen traducidas al español, con el original en portugués en la marca PT y la página indicada."),
    (r"El texto de cada sección es el del original, extraído del PDF y verificado por script\.",
     "El texto de cada sección es una traducción del original en portugués, que fue extraído del PDF y verificado por script. Las páginas marcadas son las del original."),
    # Declaração de uso de IA, para todas as línguas, sem enumerá-las.
    (r"la traducción al inglés y el código", "las traducciones a otros idiomas y el código"),
    # Léxico.
    (r"fraude dolosa", "fraude doloso"),
    (r"“bandera”", "“banner”"),
    (r"de la bandera correspondiente", "del banner correspondiente"),
    (r"sello de verificado", "distintivo de verificación"),
    (r"[Ee]l recorte por menores", lambda m: ("E" if m.group(0)[0] == "E" else "e") + "l enfoque específico en menores de edad"),
    (r"intuición suelta", "intuición aislada"),
    (r"es la que está corriendo", "es la que se está aplicando"),
    (r"comprobadamente formulad([oa])", r"formulad\1 de forma comprobable"),
    (r"que “comprobadamente causen", "que “de forma comprobada causen"),
    (r"(?:con )?baja reconstruibilidad externa", lambda m: ("con " if m.group(0).startswith("con ") else "") + "escasa posibilidad de reconstrucción externa"),
    (r"de una ingenuidad privada", "de una ingenuidad del propio consumidor"),
    (r"de ingenuidad privada", "de la ingenuidad del propio consumidor"),
    (r"La prueba jurídica no puede", "El criterio de evaluación jurídica no puede"),
    (r"un driver en modo", "un controlador (driver) en modo"),
    (r"qué verifica realmente la verificación", "qué comprueba realmente el procedimiento de verificación"),
    (r"qué verifica la verificación", "qué comprueba el procedimiento de verificación"),
    # Desdoblamiento é calco do português.
    (r"\bun desdoblamiento interno\b", "una derivación interna"),
    (r"\bdesdoblamiento interno\b", "derivación interna"),
    (r"\bdesdoblamiento funcional\b", "derivación funcional"),
    (r"\bun desdoblamiento poco explorado\b", "una derivación poco explorada"),
    (r"\bun desdoblamiento\b", "una derivación"),
    (r"\bdesdoblamientos\b", "derivaciones"),
    (r"\bDesdoblamientos\b", "Derivaciones"),
    (r"\bdesdoblamiento\b", "derivación"),
    (r"\bDesdoblamiento\b", "Derivación"),
    # Destaque é calco do português.
    (r"redactarse con destaque", "redactarse de forma destacada"),
    (r"redactadas con destaque", "redactadas de forma destacada"),
    (r"ser redactadas con destaque", "ser redactadas de forma destacada"),
    (r"términos claros y destaque para", "términos claros y realce para"),
    (r"con qué destaque", "con qué prominencia"),
    (r"con destaque para", "con énfasis en"),
    (r"destaque selectivo", "realce selectivo"),
    (r"destaque visual invertido", "realce visual invertido"),
    (r"mecanismos de destaque", "mecanismos de visibilidad destacada"),
    (r"planes de destaque", "planes de visibilidad destacada"),
    (r"promesas de destaque", "promesas de visibilidad destacada"),
    (r"pérdida de destaque", "pérdida de visibilidad"),
    (r"prácticas de destaque", "prácticas de visibilidad destacada"),
    (r"plano de destaque", "plano de prominencia"),
    (r"gana destaque", "gana visibilidad"),
    (r"por curaduría y por destaque", "por curaduría y por visibilidad destacada"),
    (r"\bun destaque ostensible", "un realce ostensible"),
    (r"\bel destaque ostensible", "el realce ostensible"),
    (r"Pesan el destaque de", "Pesan la visibilidad destacada de"),
    (r"(el ranking|el <1>ranking</1>), el destaque,", r"\1, la visibilidad destacada,"),
    (r"recomendación, destaque, reputación", "recomendación, visibilidad destacada, reputación"),
    (r"y del destaque que controla", "y de la visibilidad destacada que controla"),
    (r"el destaque efectivamente recibido", "la visibilidad destacada efectivamente recibida"),
    (r"posición de destaque", "posición destacada"),
    (r"\bdestaques\b", "posiciones destacadas"),
    (r"\bel destaque\b", "la visibilidad destacada"),
    (r"\bdestaque\b", "visibilidad destacada"),
    (r"\bDestaque\b", "Visibilidad destacada"),
]

# Referências. Conectores e meses em espanhol, títulos e nomes como estão.
MESES = {"jan.": "ene.", "fev.": "feb.", "maio": "mayo", "set.": "sept.", "out.": "oct.", "dez.": "dic."}


def referencias(s):
    if not re.search(r"Disponible en|Disponível em|Consultado el|Acesso em", s):
        return s
    s = s.replace("Disponível em", "Disponible en").replace("Acesso em", "Consultado el")
    return re.sub(r"(?<=\d )(jan\.|fev\.|maio|set\.|out\.|dez\.)(?= \d{4})", lambda m: MESES[m.group(1)], s)


def frases(t):
    return re.findall(r"[^.?]+[.?]", t)


def corrige(s):
    for novo, velhos in TITULOS.items():
        for v in velhos:
            s = s.replace(v, novo)
            # Título partido em duas marcas, uma por frase, como no h1 e nos cartões.
            fv, fn = frases(v), frases(novo)
            if len(fv) == len(fn) == 2:
                for a, b in zip(fv, fn):
                    s = re.sub(r"(<\d+>)" + re.escape(a.strip()) + r"(</\d+>)", lambda m: m.group(1) + b.strip() + m.group(2), s)
    for padrao, troca in TROCAS:
        s = re.sub(padrao, troca, s)
    return referencias(s)


def main():
    mudou = 0
    for arq in sorted(SAIDA.glob("*.jsonl")):
        linhas = arq.read_text(encoding="utf-8").splitlines()
        novas = []
        for l in linhas:
            if not l.strip():
                novas.append(l); continue
            d = json.loads(l)
            novo = corrige(d["es"])
            if novo != d["es"]:
                mudou += 1; d["es"] = novo
            novas.append(json.dumps(d, ensure_ascii=False))
        arq.write_text("\n".join(novas) + "\n", encoding="utf-8")
    print(f"segmentos corrigidos {mudou}")


if __name__ == "__main__":
    main()
