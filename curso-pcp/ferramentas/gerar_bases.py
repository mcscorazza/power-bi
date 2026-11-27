"""Gera as bases fictícias do curso Power BI para PCP e Estoque.

Uso:  python gerar_bases.py          (requer openpyxl)

A semente é fixa: rodar de novo produz sempre os mesmos dados.
Os saldos são consequência das movimentações, como em um ERP.
"""
import csv
import math
import random
import zipfile
from collections import defaultdict
from datetime import date, timedelta
from io import StringIO
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo

rnd = random.Random(2026)
SAIDA = Path(__file__).resolve().parent.parent / "dados"
INICIO, FIM = date(2025, 1, 1), date(2026, 10, 31)

# --------------------------------------------------------------- cadastros
# ID, código, item, tipo, grupo, unidade, custo padrão, lead time, tempo padrão (min/un), demanda/dia útil
ITENS = [
    (1, "PA-001", "Cadeira Fixa", "Produto Acabado", "Cadeiras", "UN", 78.0, 5, 3.0, 42),
    (2, "PA-002", "Cadeira Giratória", "Produto Acabado", "Cadeiras", "UN", 164.0, 7, 6.0, 20),
    (3, "PA-003", "Mesa Escritório 120", "Produto Acabado", "Mesas", "UN", 196.0, 7, 8.0, 12),
    (4, "PA-004", "Mesa Reunião 200", "Produto Acabado", "Mesas", "UN", 385.0, 10, 14.0, 3),
    (5, "PA-005", "Estante Aço 5P", "Produto Acabado", "Estantes", "UN", 142.0, 5, 5.0, 16),
    (6, "PA-006", "Armário 2 Portas", "Produto Acabado", "Estantes", "UN", 268.0, 10, 11.0, 6),
    (101, "MP-101", "Tubo de Aço 1pol", "Matéria-Prima", "Metais", "M", 9.5, 12, None, None),
    (102, "MP-102", "Chapa de Aço 0,9mm", "Matéria-Prima", "Metais", "KG", 8.2, 20, None, None),
    (103, "MP-103", "Chapa MDP 18mm", "Matéria-Prima", "Madeiras", "M2", 42.0, 10, None, None),
    (104, "MP-104", "Espuma Injetada", "Matéria-Prima", "Estofados", "UN", 11.0, 15, None, None),
    (105, "MP-105", "Tecido Poliéster", "Matéria-Prima", "Estofados", "M", 18.0, 18, None, None),
    (106, "MP-106", "Base Giratória", "Matéria-Prima", "Componentes", "UN", 54.0, 30, None, None),
    (107, "MP-107", "Pistão a Gás", "Matéria-Prima", "Componentes", "UN", 26.0, 35, None, None),
    (108, "MP-108", "Kit Parafusos", "Matéria-Prima", "Ferragens", "UN", 2.4, 7, None, None),
    (109, "MP-109", "Dobradiça", "Matéria-Prima", "Ferragens", "UN", 3.1, 7, None, None),
    (110, "MP-110", "Tinta em Pó Preta", "Matéria-Prima", "Químicos", "KG", 24.0, 14, None, None),
    (111, "MP-111", "Fita de Borda", "Matéria-Prima", "Madeiras", "M", 1.1, 8, None, None),
    (112, "MP-112", "Embalagem Papelão", "Matéria-Prima", "Embalagens", "UN", 4.8, 6, None, None),
]
ITEM = {i[0]: i for i in ITENS}
PAS = [i[0] for i in ITENS if i[3] == "Produto Acabado"]
MPS = [i[0] for i in ITENS if i[3] == "Matéria-Prima"]

BOM = {
    1: {101: 3.2, 104: 1, 105: 0.6, 108: 1, 110: 0.12, 112: 1},
    2: {101: 1.4, 104: 2, 105: 1.1, 106: 1, 107: 1, 108: 2, 110: 0.08, 112: 1},
    3: {101: 5.0, 103: 1.1, 108: 2, 110: 0.20, 111: 4.4, 112: 2},
    4: {101: 8.5, 103: 2.8, 108: 3, 110: 0.35, 111: 7.5, 112: 3},
    5: {102: 11.0, 108: 2, 110: 0.30, 112: 1},
    6: {102: 6.0, 103: 1.9, 108: 3, 109: 4, 110: 0.18, 111: 6.0, 112: 2},
}

DEPOSITOS = [(1, "Almoxarifado MP", "Matéria-Prima"), (2, "Expedição PA", "Produto Acabado")]
LINHAS = [(1, "Linha 1 - Cadeiras", "Montagem", [1, 2]),
          (2, "Linha 2 - Mesas", "Marcenaria", [3, 4]),
          (3, "Linha 3 - Aço", "Metalurgia", [5, 6])]
FORNECEDORES = [
    (1, "Aços Paraná", "PR", [101, 102]), (2, "Metalúrgica Vale", "SP", [101, 102]),
    (3, "Painéis Sul", "SC", [103, 111]), (4, "Conforto Espumas", "SP", [104, 105]),
    (5, "Mecanismos Orion", "RS", [106, 107]), (6, "Ferragens União", "MG", [108, 109]),
    (7, "Química Cores", "SP", [110]), (8, "PackBem Embalagens", "PR", [112]),
]
CLIENTES_NOMES = [
    ("Móveis Horizonte", "SP"), ("Office Center", "RJ"), ("Casa & Escritório", "MG"),
    ("Atacado Planalto", "GO"), ("Distribuidora Litoral", "SC"), ("Mobiliare Corporativo", "SP"),
    ("Comercial Araucária", "PR"), ("Nordeste Móveis", "PE"), ("Bahia Office", "BA"),
    ("Gaúcha Interiores", "RS"), ("Rede Escolar Saber", "SP"), ("Grupo Alvorada", "DF"),
    ("Ceará Equipamentos", "CE"), ("Capixaba Corp", "ES"), ("Pantanal Atacado", "MT"),
]
REGIAO = {"SP": "Sudeste", "RJ": "Sudeste", "MG": "Sudeste", "ES": "Sudeste", "PR": "Sul",
          "SC": "Sul", "RS": "Sul", "GO": "Centro-Oeste", "DF": "Centro-Oeste",
          "MT": "Centro-Oeste", "PE": "Nordeste", "BA": "Nordeste", "CE": "Nordeste"}
SAZONAL = {1: .85, 2: 1.05, 3: 1.10, 4: .98, 5: 1.0, 6: .92,
           7: .95, 8: 1.06, 9: 1.08, 10: 1.12, 11: 1.15, 12: .78}


def util(d):
    return d.weekday() < 5


def prox_util(d):
    while not util(d):
        d += timedelta(1)
    return d


def soma_uteis(d, n):
    while n > 0:
        d += timedelta(1)
        if util(d):
            n -= 1
    return d


def tendencia(d):
    return 1.08 if d.year == 2026 else 1.0


# consumo médio diário esperado de cada matéria-prima
uso_mp = defaultdict(float)
for pa, comps in BOM.items():
    for mp, q in comps.items():
        uso_mp[mp] += q * ITEM[pa][9]

seguranca, lote = {}, {}
for pa in PAS:
    seguranca[pa] = round(ITEM[pa][9] * 5)
    lote[pa] = round(ITEM[pa][9] * 5 / 10) * 10 or 10
for mp in MPS:
    seguranca[mp] = int(math.ceil(uso_mp[mp] * 5 / 10) * 10)
    lote[mp] = int(math.ceil(uso_mp[mp] * 15 / 50) * 50)

FOLGA = -2   # dias de cobertura somados ao lead time na política de produção
PICOS = {(2025, 5, 2), (2025, 9, 5), (2026, 3, 1), (2026, 8, 3), (2026, 10, 2), (2026, 10, 6)}

# --------------------------------------------------------------- simulação
saldo = defaultdict(float)
movs, producao, compras, demanda, plano = [], [], [], [], []


def mover(d, item, tipo, qtd, doc):
    qtd = round(qtd, 2)
    if qtd == 0:
        return
    saldo[item] = round(saldo[item] + qtd, 2)
    assert saldo[item] >= -1e-6, (d, item, tipo, qtd)
    dep = 2 if item in PAS else 1
    movs.append([len(movs) + 1, d, item, dep, tipo, qtd, doc])


for pa in PAS:
    mover(INICIO, pa, "Saldo Inicial", round(ITEM[pa][9] * 10), "INVENTARIO-2025")
for mp in MPS:
    mover(INICIO, mp, "Saldo Inicial", round(uso_mp[mp] * (ITEM[mp][7] * 0.8 + 8)), "INVENTARIO-2025")

# plano mensal de produção: previsão de demanda com erro
mes = INICIO
while mes <= FIM:
    prox = date(mes.year + (mes.month == 12), mes.month % 12 + 1, 1)
    dias = sum(util(mes + timedelta(k)) for k in range((prox - mes).days))
    for pa in PAS:
        q = ITEM[pa][9] * dias * SAZONAL[mes.month] * tendencia(mes) * rnd.uniform(.93, 1.10)
        plano.append([mes, pa, int(round(q / 10) * 10)])
    mes = prox

clientes_peso = [rnd.uniform(.4, 2.5) for _ in CLIENTES_NOMES]
envios = defaultdict(list)   # dia -> linhas de pedido a expedir
d, pedido = INICIO, 1000
while d <= FIM:
    # recebimentos de compra
    for c in compras:
        if c["chega"] == d:
            c["recebimento"] = d
            mover(d, c["item"], "Entrada Compra", c["qtd"], c["doc"])

    # encerramento de ordens com baixa de componentes (backflush)
    for op in producao:
        if op["encerra"] == d:
            alvo = int(round(op["plan"] * rnd.triangular(.90, 1.03, 1.0)))
            refugo = int(round(alvo * rnd.triangular(.005, .06, .018)))
            while alvo > 0 and any(q * (alvo + refugo) > saldo[mp] for mp, q in BOM[op["item"]].items()):
                alvo = int(alvo * .9)
                refugo = min(refugo, alvo // 20)
            op["conclusao"], op["boa"], op["refugo"] = d, alvo, refugo if alvo else 0
            total = op["boa"] + op["refugo"]
            for mp, q in BOM[op["item"]].items():
                mover(d, mp, "Consumo Produção", -q * total, op["doc"])
            mover(d, op["item"], "Entrada Produção", op["boa"], op["doc"])
            padrao_h = total * ITEM[op["item"]][8] / 60
            desempenho = rnd.triangular(.78, .98, .91)
            disp = rnd.triangular(.76, .97, .89)
            operando = padrao_h / desempenho if total else 0
            programadas = operando / disp if total else 8.0
            op["h_prog"], op["h_par"] = round(programadas, 2), round(programadas - operando, 2)

    # pedidos de venda
    if util(d):
        for pa in PAS:
            pico = 1.55 if (d.year, d.month, pa) in PICOS else 1.0
            restante = ITEM[pa][9] * SAZONAL[d.month] * tendencia(d) * pico * rnd.uniform(.55, 1.45)
            while restante >= 1:
                q = max(1, int(round(min(restante, rnd.uniform(.25, .8) * max(ITEM[pa][9], 4)))))
                restante -= q
                pedido += 1
                prometida = soma_uteis(d, rnd.randint(3, 8))
                atraso = 0 if rnd.random() < .88 else rnd.randint(1, 4)
                cli = rnd.choices(range(1, len(CLIENTES_NOMES) + 1), clientes_peso)[0]
                linha = {"doc": f"PV-{pedido}", "data": d, "prometida": prometida, "entrega": None,
                         "item": pa, "cliente": cli, "qtd": q, "atendida": 0,
                         "preco": round(ITEM[pa][6] * 1.72 * rnd.uniform(.95, 1.05), 2),
                         "status": "Em Aberto"}
                demanda.append(linha)
                envios[soma_uteis(prometida, atraso) if atraso else prometida].append(linha)

    # expedição
    for ln in envios.pop(d, []):
        disponivel = int(saldo[ln["item"]])
        atendida = min(ln["qtd"], disponivel)
        if atendida:
            ln["atendida"], ln["entrega"] = atendida, d
            mover(d, ln["item"], "Saída Venda", -atendida, ln["doc"])
        ln["status"] = ("Entregue" if atendida == ln["qtd"] else
                        "Parcial" if atendida else "Não Atendido")

    # ordens de produção: abertas às segundas e quintas
    if d.weekday() in (0, 3):
        for linha_id, _, _, itens_linha in LINHAS:
            for pa in itens_linha:
                em_processo = sum(o["plan"] for o in producao
                                  if o["item"] == pa and o["conclusao"] is None)
                carteira = sum(x["qtd"] for x in demanda[-600:]
                               if x["item"] == pa and x["status"] == "Em Aberto")
                dia = ITEM[pa][9] * SAZONAL[d.month] * tendencia(d)
                alvo = carteira + dia * (ITEM[pa][7] + FOLGA)
                falta = alvo - saldo[pa] - em_processo
                if falta > lote[pa] * .4:
                    qtd = int(math.ceil(falta * rnd.uniform(.9, 1.08) / 10) * 10)
                    prazo = soma_uteis(d, ITEM[pa][7])
                    atraso = 0 if rnd.random() < .84 else rnd.randint(1, 4)
                    producao.append({"doc": f"OP-{len(producao) + 5001}", "abertura": d,
                                     "prevista": prazo, "item": pa, "linha": linha_id, "plan": qtd,
                                     "encerra": soma_uteis(prazo, atraso) if atraso else prazo,
                                     "conclusao": None, "boa": 0, "refugo": 0,
                                     "h_prog": None, "h_par": None})

    # compras por ponto de pedido
    if util(d):
        for mp in MPS:
            transito = sum(c["qtd"] for c in compras if c["item"] == mp and c["recebimento"] is None)
            diario = uso_mp[mp] * SAZONAL[d.month] * tendencia(d)
            ponto = seguranca[mp] + diario * ITEM[mp][7] * 1.45
            if saldo[mp] + transito < ponto:
                qtd = int(math.ceil(max(lote[mp], ponto - saldo[mp] - transito + diario * 8) / 50) * 50)
                forn = rnd.choice([f for f in FORNECEDORES if mp in f[3]])[0]
                prevista = prox_util(d + timedelta(ITEM[mp][7]))
                atraso = 0 if rnd.random() < .76 else rnd.randint(2, 14)
                compras.append({"doc": f"OC-{len(compras) + 3001}", "data": d, "prevista": prevista,
                                "chega": prox_util(prevista + timedelta(atraso)), "recebimento": None,
                                "item": mp, "forn": forn, "qtd": qtd,
                                "preco": round(ITEM[mp][6] * rnd.uniform(.94, 1.08), 2)})

    # ajuste de inventário no último dia útil do mês
    if util(d) and prox_util(d + timedelta(1)).month != d.month:
        for item in rnd.sample([i[0] for i in ITENS], 4):
            aj = round(saldo[item] * rnd.uniform(-.02, .008))
            if aj:
                mover(d, item, "Ajuste Inventário", aj, f"INV-{d:%Y%m}")
    d += timedelta(1)

# pedidos cuja expedição cairia depois do corte continuam "Em Aberto"

# conferências de integridade
por_item = defaultdict(float)
for m in movs:
    por_item[m[2]] += m[5]
assert all(abs(por_item[k] - saldo[k]) < .01 for k in por_item)
assert abs(sum(m[5] for m in movs if m[4] == "Saída Venda") + sum(x["atendida"] for x in demanda)) < .01
assert abs(sum(m[5] for m in movs if m[4] == "Entrada Produção") - sum(o["boa"] for o in producao)) < .01


# --------------------------------------------------------------- gravação
def aba(wb, nome, cabecalho, linhas):
    ws = wb.create_sheet(nome)
    ws.append(cabecalho)
    for linha in linhas:
        ws.append(linha)
    for col in ws.iter_cols(min_row=1):
        letra = col[0].column_letter
        ws.column_dimensions[letra].width = max(
            len(str(c.value)) if c.value is not None else 0 for c in col[:200]) + 4
        for c in col[1:]:
            if isinstance(c.value, date):
                c.number_format = "dd/mm/yyyy"
    ws.freeze_panes = "A2"
    t = Table(displayName=nome, ref=ws.dimensions)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(t)


SAIDA.mkdir(parents=True, exist_ok=True)
wb = Workbook()
wb.remove(wb.active)
aba(wb, "dItens", ["ItemID", "CodItem", "Item", "Tipo", "Grupo", "Unidade", "CustoPadrao",
                   "LeadTimeDias", "TempoPadraoMin", "EstoqueSeguranca", "LoteMinimo"],
    [[*i[:7], i[7], i[8], seguranca[i[0]], lote[i[0]]] for i in ITENS])
aba(wb, "dDepositos", ["DepositoID", "Deposito", "TipoDeposito"], [list(x) for x in DEPOSITOS])
aba(wb, "dLinhas", ["LinhaID", "Linha", "Setor", "EmailResponsavel"],
    [[*x[:3], f"supervisor.{x[2].lower()}@aurora.example"] for x in LINHAS])
aba(wb, "dFornecedores", ["FornecedorID", "Fornecedor", "UF"], [list(x[:3]) for x in FORNECEDORES])
aba(wb, "dClientes", ["ClienteID", "Cliente", "UF", "Regiao"],
    [[k, n, uf, REGIAO[uf]] for k, (n, uf) in enumerate(CLIENTES_NOMES, 1)])
aba(wb, "bEstrutura", ["ItemPaiID", "ComponenteID", "QtdPorUnidade"],
    [[pa, mp, q] for pa, comps in BOM.items() for mp, q in comps.items()])
aba(wb, "fMovimentos", ["MovimentoID", "Data", "ItemID", "DepositoID", "TipoMovimento",
                        "Quantidade", "Documento"], movs)
aba(wb, "fDemanda", ["Pedido", "DataPedido", "DataPrometida", "DataEntrega", "ItemID", "ClienteID",
                     "QtdPedida", "QtdAtendida", "PrecoUnitario", "Status"],
    [[x["doc"], x["data"], x["prometida"], x["entrega"], x["item"], x["cliente"], x["qtd"],
      x["atendida"], x["preco"], x["status"]] for x in demanda])
aba(wb, "fProducao", ["OP", "DataAbertura", "DataPrevista", "DataConclusao", "ItemID", "LinhaID",
                      "QtdPlanejada", "QtdBoa", "QtdRefugo", "HorasProgramadas", "HorasParadas",
                      "Status"],
    [[o["doc"], o["abertura"], o["prevista"], o["conclusao"], o["item"], o["linha"], o["plan"],
      o["boa"], o["refugo"], o["h_prog"], o["h_par"],
      "Encerrada" if o["conclusao"] else "Aberta"] for o in producao])
aba(wb, "fPlanoProducao", ["Mes", "ItemID", "QtdPlano"], plano)
aba(wb, "fCompras", ["OrdemCompra", "DataPedido", "DataPrevista", "DataRecebimento", "ItemID",
                     "FornecedorID", "Quantidade", "PrecoUnitario"],
    [[c["doc"], c["data"], c["prevista"], c["recebimento"], c["item"], c["forn"], c["qtd"],
      c["preco"]] for c in compras])
wb.save(SAIDA / "Base_PCP_Estoque.xlsx")

# CSVs mensais (Módulo 2): formato brasileiro
with zipfile.ZipFile(SAIDA / "MovimentosMensais_2025.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for m in range(1, 13):
        buf = StringIO()
        w = csv.writer(buf, delimiter=";", lineterminator="\r\n")
        w.writerow(["MovimentoID", "Data", "ItemID", "DepositoID", "TipoMovimento", "Quantidade", "Documento"])
        for r in movs:
            if r[1].year == 2025 and r[1].month == m:
                w.writerow([r[0], f"{r[1]:%d/%m/%Y}", r[2], r[3], r[4],
                            f"{r[5]:.2f}".replace(".", ","), r[6]])
        z.writestr(f"MovimentosMensais/Movimentos_2025_{m:02d}.csv", buf.getvalue().encode("utf-8-sig"))


# --------------------------------------------------------------- exercício sujo (Módulo 3)
def br(v):
    return f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


wb = Workbook()
ws = wb.active
ws.title = "Estoque_Sujo"
ws.append(["RELATÓRIO DE POSIÇÃO DE ESTOQUE"])
ws.append(["Emitido pelo ERP - uso interno"])
ws.append([])
ws.append(["Data Posição", "Código", "Descrição", "Depósito", "Saldo", "Custo Unitário"])
limpas = []
for k in range(60):
    i = ITENS[k % len(ITENS)]
    dia = date(2026, 10, 1) + timedelta(7 * (k // len(ITENS)))
    qtd = round(rnd.uniform(20, 2500), 2)
    dep = "Expedição PA" if i[3] == "Produto Acabado" else "Almoxarifado MP"
    sem_saldo = k % 17 == 5
    limpas.append((dia, i[1], dep, None if sem_saldo else qtd, i[6]))
    texto_data = f"{dia:%d/%m/%Y}" if k % 3 else f"{dia:%Y-%m-%d}"
    cod = [i[1], f" {i[1]} ", i[1].lower()][k % 3]
    desc = [i[2], i[2].upper(), f"  {i[2].lower()} "][(k + 1) % 3]
    dep_sujo = [dep, dep.upper(), f"{dep}  "][(k + 2) % 3]
    linha = [texto_data, cod, desc, dep_sujo, "-" if sem_saldo else br(qtd), f"R$ {br(i[6])}"]
    ws.append(linha)
    if k in (7, 23, 41):
        ws.append(linha)                       # duplicata exata
    if k in (11, 35):
        ws.append([])                          # linha vazia
ws.append(["TOTAL", None, None, None, br(sum(x[3] or 0 for x in limpas)), None])
for col, larg in zip("ABCDEF", (16, 14, 28, 22, 14, 18)):
    ws.column_dimensions[col].width = larg

ws = wb.create_sheet("Plano_Largo")
meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
ws.append(["Código", "Item", *meses])
for pa in PAS:
    ws.append([ITEM[pa][1], ITEM[pa][2],
               *[int(round(ITEM[pa][9] * 21 * SAZONAL[m] / 10) * 10) for m in range(1, 13)]])
ws.column_dimensions["B"].width = 24

ws = wb.create_sheet("Itens_Cadastro")
ws.append(["Item (Código - Descrição)", "Localização"])
for n, i in enumerate(ITENS):
    ws.append([f"{i[1]} - {i[2]}", f"R{n % 4 + 1:02d}-P{n % 6 + 1:02d}-N{n % 3 + 1}"])
ws.column_dimensions["A"].width = 36
ws.column_dimensions["B"].width = 16
for w_ in wb:
    cab = 4 if w_.title == "Estoque_Sujo" else 1
    for c in w_[cab]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="DDEBF7")
wb.save(SAIDA / "Exercicio_Limpeza_PCP.xlsx")


# --------------------------------------------------------------- gabarito
def soma(it, f):
    return sum(f(x) for x in it)


print(f"linhas: mov={len(movs)} demanda={len(demanda)} producao={len(producao)} "
      f"compras={len(compras)} plano={len(plano)} bom={sum(map(len, BOM.values()))}")
ped, ate = soma(demanda, lambda x: x["qtd"]), soma(demanda, lambda x: x["atendida"])
fech = [x for x in demanda if x["status"] != "Em Aberto"]
pf = soma(fech, lambda x: x["qtd"])
print("pedida", ped, "atendida", ate, "pedida_fechada", pf, "fill", ate / pf)
print("receita", soma(demanda, lambda x: x["atendida"] * x["preco"]))
otif = sum(x["status"] == "Entregue" and x["entrega"] <= x["prometida"] for x in fech)
print("linhas fechadas", len(fech), "otif", otif / len(fech))
boa, ref = soma(producao, lambda o: o["boa"]), soma(producao, lambda o: o["refugo"])
enc = [o for o in producao if o["conclusao"]]
print("boa", boa, "refugo", ref, "refugo%", ref / (boa + ref), "OPs enc", len(enc), "abertas", len(producao) - len(enc))
pl = soma(plano, lambda p: p[2])
print("plano", pl, "aderencia", boa / pl)
valor = sum(saldo[i[0]] * i[6] for i in ITENS)
print("saldo total", round(sum(saldo.values()), 2), "valor", valor)
for tipo in ("Produto Acabado", "Matéria-Prima"):
    print(tipo, "saldo", round(sum(saldo[i[0]] for i in ITENS if i[3] == tipo), 2),
          "valor", sum(saldo[i[0]] * i[6] for i in ITENS if i[3] == tipo),
          "mov", sum(m[3] == (2 if tipo == "Produto Acabado" else 1) for m in movs))
for i in ITENS:
    print(i[1], "saldo", saldo[i[0]], "seg", seguranca[i[0]])
for ano in (2025, 2026):
    do = [x for x in demanda if x["data"].year == ano]
    s31 = sum(m[5] * ITEM[m[2]][6] for m in movs if m[1].year <= ano)
    print(ano, "pedida", soma(do, lambda x: x["qtd"]), "atendida", soma(do, lambda x: x["atendida"]),
          "valor estoque fim", s31)
    ent = [x for x in demanda if x["entrega"] and x["entrega"].year == ano]
    print(ano, "atendida por data de entrega", soma(ent, lambda x: x["atendida"]))
for g in ("Cadeiras", "Mesas", "Estantes"):
    ids = [i[0] for i in ITENS if i[4] == g]
    a = [x for x in fech if x["item"] in ids]
    print(g, "pedida", soma([x for x in demanda if x["item"] in ids], lambda x: x["qtd"]),
          "atendida", soma(a, lambda x: x["atendida"]),
          "fill", soma(a, lambda x: x["atendida"]) / soma(a, lambda x: x["qtd"]))
print("abaixo seguranca", [i[1] for i in ITENS if saldo[i[0]] < seguranca[i[0]]])
st = defaultdict(int)
for x in demanda:
    st[x["status"]] += 1
print(dict(st))
hp, hs = soma(enc, lambda o: o["h_prog"]), soma(enc, lambda o: o["h_par"])
print("disp", (hp - hs) / hp, "desemp", soma(enc, lambda o: (o["boa"] + o["refugo"]) * ITEM[o["item"]][8] / 60) / (hp - hs))
print("sujo: linhas limpas", len(limpas), "soma saldo", br(sum(x[3] or 0 for x in limpas)),
      "nulos", sum(x[3] is None for x in limpas))
