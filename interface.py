"""Interface web local e acessível para o MVP de almoxarifado.

Execute com: py interface.py
Depois acesse: http://127.0.0.1:8000
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from html import escape
import os

from app import cadastrar_item, registrar_entrada, registrar_saida, consultar_estoque

# Dados demonstrativos mantidos em memória enquanto a aplicação estiver aberta.
estoque = {
    "FRE-001": {"nome": "Pastilha de freio", "quantidade": 24},
    "FIL-002": {"nome": "Filtro de óleo", "quantidade": 18},
    "LMP-003": {"nome": "Lâmpada 24V", "quantidade": 32},
    "RET-004": {"nome": "Retentor de roda", "quantidade": 12},
}
mensagem = ""


def pagina():
    itens = consultar_estoque(estoque)
    linhas = "".join(
        f"<tr><td>{escape(i['codigo'])}</td><td>{escape(i['nome'])}</td>"
        f"<td><strong>{i['quantidade']}</strong></td></tr>"
        for i in itens
    )
    aviso = f'<p class="notice" role="status" aria-live="polite">{escape(mensagem)}</p>' if mensagem else ""
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Almoxarifado | Controle de estoque</title>
<style>
:root{{--bg:#f3f6fa;--surface:#fff;--ink:#172337;--muted:#526174;--primary:#174ea6;--line:#d5deea;}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Arial,sans-serif}}
header{{background:#12345a;color:#fff;padding:24px max(20px,calc((100% - 1080px)/2))}}
main{{max-width:1080px;margin:28px auto;padding:0 20px}} h1{{margin:0;font-size:1.8rem}} header p{{margin:5px 0 0;color:#e5eefb}}
.toolbar,.panel{{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:18px;margin-bottom:18px}}
.toolbar{{display:flex;gap:10px;flex-wrap:wrap;align-items:center}}
button{{background:var(--primary);color:#fff;border:0;border-radius:7px;padding:11px 15px;font-weight:bold;cursor:pointer}}
button:focus,input:focus{{outline:3px solid #f0a500;outline-offset:2px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:18px}} h2{{font-size:1.2rem;margin:0 0 14px}}
label{{display:block;font-weight:bold;margin:10px 0 4px}} input{{width:100%;padding:10px;border:1px solid #9aa9bb;border-radius:6px;font:inherit}}
form button{{margin-top:14px}} table{{width:100%;border-collapse:collapse}} th,td{{padding:12px;text-align:left;border-bottom:1px solid var(--line)}}
th{{background:#eaf0f8}} .notice{{background:#e8f3e9;border-left:4px solid #238636;padding:10px}}
.small{{color:var(--muted);font-size:.92rem}} .contrast{{--bg:#000;--surface:#000;--ink:#fff;--muted:#fff;--primary:#ffeb00;--line:#fff}}
.contrast button{{background:#ffeb00;color:#000;border:2px solid #fff}} .contrast th{{background:#222;color:#fff}}
.large{{font-size:20px}}
@media(max-width:700px){{.grid{{grid-template-columns:1fr}}}}
</style>
</head>
<body>
<header><h1>Controle de Almoxarifado</h1><p>Consulta e movimentação de peças</p></header>
<main>
<section class="toolbar" aria-label="Opções de acessibilidade">
<strong>Acessibilidade:</strong>
<button type="button" onclick="document.body.classList.toggle('contrast')" aria-label="Ativar ou desativar alto contraste">Alto contraste</button>
<button type="button" onclick="document.body.classList.toggle('large')" aria-label="Aumentar ou restaurar tamanho do texto">Aumentar texto</button>
<span class="small">Os controles alteram a aparência desta tela.</span>
</section>
{aviso}
<section class="panel"><h2>Estoque disponível</h2>
<table><thead><tr><th scope="col">Código</th><th scope="col">Peça</th><th scope="col">Quantidade</th></tr></thead>
<tbody>{linhas}</tbody></table>
<p class="small">Total de itens cadastrados: {len(itens)}</p></section>
<div class="grid">
<section class="panel"><h2>Cadastrar peça</h2>
<form method="post" action="/cadastrar">
<label for="codigo">Código</label><input id="codigo" name="codigo" required>
<label for="nome">Nome da peça</label><input id="nome" name="nome" required>
<label for="qtd">Quantidade inicial</label><input id="qtd" name="quantidade" type="number" min="0" value="0" required>
<button type="submit">Cadastrar peça</button></form></section>
<section class="panel"><h2>Registrar movimentação</h2>
<form method="post" action="/movimentar">
<label for="codmov">Código da peça</label><input id="codmov" name="codigo" required>
<label for="quantmov">Quantidade</label><input id="quantmov" name="quantidade" type="number" min="1" required>
<div style="display:flex;gap:10px;flex-wrap:wrap">
<button name="tipo" value="entrada" type="submit">Registrar entrada</button>
<button name="tipo" value="saida" type="submit">Registrar saída</button>
</div></form></section>
</div>
<p class="small">MVP demonstrativo: os dados ficam em memória e são reiniciados ao encerrar a aplicação.</p>
</main></body></html>"""


class Servidor(BaseHTTPRequestHandler):
    def responder(self, status=200):
        corpo = pagina().encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        self.responder()

    def do_POST(self):
        global mensagem
        tamanho = int(self.headers.get("Content-Length", 0))
        dados = parse_qs(self.rfile.read(tamanho).decode("utf-8"))
        try:
            codigo = dados.get("codigo", [""])[0].strip().upper()
            quantidade = int(dados.get("quantidade", ["0"])[0])
            if self.path == "/cadastrar":
                nome = dados.get("nome", [""])[0].strip()
                cadastrar_item(estoque, codigo, nome, quantidade)
                mensagem = f"Peça {codigo} cadastrada com sucesso."
            elif self.path == "/movimentar":
                tipo = dados.get("tipo", [""])[0]
                if tipo == "entrada":
                    registrar_entrada(estoque, codigo, quantidade)
                    mensagem = f"Entrada de {quantidade} unidade(s) registrada para {codigo}."
                elif tipo == "saida":
                    registrar_saida(estoque, codigo, quantidade)
                    mensagem = f"Saída de {quantidade} unidade(s) registrada para {codigo}."
                else:
                    raise ValueError("Tipo de movimentação inválido.")
            else:
                mensagem = "Operação não reconhecida."
        except (ValueError, TypeError) as erro:
            mensagem = f"Não foi possível concluir: {erro}"
        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()

    def log_message(self, formato, *args):
        print(f"[MVP] {formato % args}")


import os

if __name__ == "__main__":
    host = "0.0.0.0"
    port = int(os.environ.get("PORT", 8000))

    print(f"MVP disponível na porta {port}")
    HTTPServer((host, port), Servidor).serve_forever()