# Protótipo do painel gerencial do MIMA-ED (três visões), com os dados da análise.
# Usado pelo notebook analise_plp_dpesp.ipynb. Recebe as tabelas que o notebook monta:
#   cursos: cursos do Programa; tm: cursos com município (coluna mun normalizada);
#   rede: municípios com unidade por ano; agg: atendimentos por município e ano (civel, vd)
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

FS = 1.0  # escala das fontes (1.2 na versão impressa do TCC)
AZUL, CINZA, TINTA, SEC, GRADE, ALERTA = "#2a78d6", "#c9c8c3", "#1d1d1b", "#5f5e5a", "#e6e5e1", "#b3261e"
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.edgecolor": CINZA, "axes.labelcolor": SEC,
                     "xtick.color": SEC, "ytick.color": SEC})

NOMES = {"RIBEIRAO PRETO": "Ribeirão Preto", "MOGI DAS CRUZES": "Mogi das Cruzes", "ITAPECERICA DA SERRA": "Itapecerica da Serra",
         "ITAPETININGA": "Itapetininga", "SAO JOSE DO RIO PRETO": "São José do Rio Preto", "TABOAO DA SERRA": "Taboão da Serra",
         "FRANCISCO MORATO": "Francisco Morato", "ITANHAEM": "Itanhaém", "SAO VICENTE": "São Vicente", "JUNDIAI": "Jundiaí",
         "SAO CARLOS": "São Carlos", "MARILIA": "Marília", "ARACATUBA": "Araçatuba", "CARAPICUIBA": "Carapicuíba"}
def bonito(m):
    return NOMES.get(m, " ".join(w.lower() if w in ("DA", "DAS", "DE", "DO", "DOS") else w.capitalize() for w in m.split()))

def _base(titulo, publico, rodape=True):
    fig = plt.figure(figsize=(13, 7.3), dpi=150, facecolor="white")
    fig.text(0.03, 0.955, titulo, fontsize=17 * FS, weight="bold", color=TINTA)
    fig.text(0.03, 0.918, publico, fontsize=10.5 * FS, color=SEC)
    fig.text(0.97, 0.955, "MIMA-ED · protótipo", fontsize=10 * FS, color=SEC, ha="right")
    if rodape: fig.text(0.03, 0.02, "Fonte: registros administrativos e anuários estatísticos da DPESP (2013–2025). "
             "Quadros tracejados: informação que depende da padronização dos registros.", fontsize=8.5 * FS, color=SEC)
    return fig

def _kpis(fig, itens, y=0.74, h=0.14):
    n = len(itens); w = (0.94 - 0.02 * (n - 1)) / n
    for i, (valor, rotulo, nota) in enumerate(itens):
        x = 0.03 + i * (w + 0.02)
        ax = fig.add_axes([x, y, w, h]); ax.axis("off")
        ax.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.06",
                                    fc="#f6f5f2", ec="none", transform=ax.transAxes))
        ax.text(0.06, 0.62, valor, fontsize=22 * FS, weight="bold", color=TINTA, transform=ax.transAxes, va="center")
        ax.text(0.06, 0.30, rotulo, fontsize=10 * FS, color=TINTA, transform=ax.transAxes, va="center")
        ax.text(0.06, 0.12, nota, fontsize=8.5 * FS, color=SEC, transform=ax.transAxes, va="center")

def _estilo(ax, titulo):
    ax.set_title(titulo, loc="left", fontsize=11.5 * FS, weight="bold", color=TINTA, pad=10)
    for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GRADE, lw=0.7); ax.set_axisbelow(True); ax.tick_params(labelsize=9 * FS)

def _pendente(fig, ret, titulo, texto):
    ax = fig.add_axes(ret); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.01, 0.01), 0.98, 0.98, boxstyle="round,pad=0,rounding_size=0.04", fc="white",
                                ec=CINZA, lw=1.2, ls=(0, (5, 4)), transform=ax.transAxes))
    ax.text(0.06, 0.86, titulo, fontsize=11.5 * FS, weight="bold", color=SEC, transform=ax.transAxes, va="top")
    ax.text(0.06, 0.70, texto, fontsize=9.5 * FS, color=SEC, transform=ax.transAxes, va="top", linespacing=1.5)

def visao_estrategica(cursos, tm, rede, ano=2025):
    anos = list(range(2013, ano + 1))
    n_rede = rede.groupby("ano").municipio.nunique().reindex(anos, fill_value=0)
    com = [len(set(tm[tm.ano == a].mun) & set(rede[rede.ano == a].municipio)) for a in anos]
    cob = [100 * c / r for c, r in zip(com, n_rede)]
    vagas = cursos.groupby("ano").vagas.sum().reindex(anos, fill_value=0)
    fig = _base("Visão estratégica · cobertura da rede", "Para a Defensoria Pública-Geral: onde o Programa está em relação à rede")
    _kpis(fig, [(f"{n_rede[ano]}", "municípios com unidade", f"em {ano}"),
                (f"{com[-1]}", "com turma registrada", f"em {ano}"),
                (f"{cob[-1]:.1f}%".replace(".", ","), "cobertura identificada", "unidade com turma ÷ unidade"),
                (f"{int(vagas.sum()):,}".replace(",", "."), "vagas registradas", f"2013–{ano}")])
    ax = fig.add_axes([0.05, 0.10, 0.42, 0.52]); _estilo(ax, "Cobertura identificada da rede, por ano (%)")
    ax.plot(anos, cob, color=AZUL, lw=2.2, marker="o", ms=5)
    ax.set_ylim(0, max(cob) * 1.25); ax.set_xticks(anos); ax.set_xticklabels([str(a) for a in anos], fontsize=8 * FS)
    for a, c in zip(anos, cob):
        if a in (anos[0], anos[-1]): ax.annotate(f"{c:.1f}%".replace(".", ","), (a, c), xytext=(0, 8),
                                                 textcoords="offset points", ha="center", fontsize=9 * FS, color=TINTA)
    ax2 = fig.add_axes([0.55, 0.10, 0.42, 0.52]); _estilo(ax2, "Municípios com unidade e com turma, por ano")
    x = range(len(anos))
    ax2.bar([i - 0.2 for i in x], n_rede, 0.38, color=CINZA, label="com unidade")
    ax2.bar([i + 0.2 for i in x], [len(set(tm[tm.ano == a].mun)) for a in anos], 0.38, color=AZUL, label="com turma")
    ax2.set_xticks(list(x)); ax2.set_xticklabels([str(a) for a in anos], fontsize=8 * FS)
    ax2.legend(frameon=False, fontsize=9 * FS, loc="upper left", ncol=2)
    return fig

def visao_tatica(cursos, tm, rede, agg, ano=2025, top=8):
    fig = _base("Visão tática · território e público", "Para a EDEPE e o NUDEM: onde expandir e quem o Programa alcança")
    sem = agg[(agg.ano == ano) & (agg.municipio != "SAO PAULO") & agg.municipio.isin(rede[rede.ano == ano].municipio)]
    sem = sem[~sem.municipio.isin(tm.mun)].sort_values("vd", ascending=False).head(top)
    mun = cursos.groupby(cursos.municipio.fillna("Não informado")).vagas.sum().sort_values(ascending=False)
    abc = mun[["Mauá", "São Bernardo do Campo", "Santo André", "São Caetano do Sul"]].sum() / mun.sum()
    _kpis(fig, [(f"{tm.mun.nunique()}", "municípios com turma", "2013–2025"),
                (f"{len(set(rede.municipio) & set(tm.mun))} de {rede.municipio.nunique()}", "com unidade tiveram turma", "2013–2025"),
                (f"{abc:.1%}".replace(".", ","), "das vagas no ABC", "concentração territorial"),
                (f"{cursos.municipio.isna().sum()}", "cursos sem município", "registro incompleto")])
    fig.text(0.03, 0.655, f"Unidades sem turma registrada: atendimentos em violência doméstica ({ano})",
             fontsize=11.5 * FS, weight="bold", color=TINTA)
    ax = fig.add_axes([0.19, 0.10, 0.31, 0.52]); _estilo(ax, "")
    ax.barh([bonito(m) for m in sem.municipio][::-1], sem.vd[::-1], color=AZUL, height=0.6)
    ax.grid(axis="x", color=GRADE, lw=0.7); ax.grid(axis="y", visible=False)
    for i, v in enumerate(sem.vd[::-1]): ax.text(v + 30, i, f"{v:,}".replace(",", "."), va="center", fontsize=9 * FS, color=TINTA)
    _pendente(fig, [0.58, 0.10, 0.39, 0.52], "Perfil das participantes × vulnerabilidade",
              "Idade, raça/cor, renda e território das inscritas,\ncruzados com indicadores de vulnerabilidade\ne de violência contra a mulher.\n\n"
              "Depende da ficha de inscrição padronizada\n(etapa 3 do MIMA-ED).")
    return fig

def visao_operacional(cursos, desde=2023):
    fig = _base("Visão operacional · turmas", "Para as unidades e coordenações locais: andamento e qualidade do registro de cada turma")
    t = cursos[cursos.ano >= desde].copy()
    campos = ["municipio", "vagas", "inscritos", "concluintes"]
    comp = t[campos].notna().mean().mean()
    alertas = int((t.concluintes > t.vagas).sum() + t.inscritos.isna().sum())
    t1 = t[t.inscritos.notna()].iloc[0]
    _kpis(fig, [(f"{len(t)}", "turmas registradas", f"{desde}–2025"),
                (f"{comp:.0%}", "completude dos campos", "de 4 campos por turma"),
                (f"{t1.inscritos / t1.vagas:.1f}".replace(".", ","), "inscritas por vaga", "única turma com inscritas"),
                (f"{alertas}", "alertas de registro", "campo ausente ou incoerente")])
    ax = fig.add_axes([0.03, 0.08, 0.59, 0.56]); ax.axis("off")
    ax.set_title("Turmas e alertas de registro", loc="left", fontsize=11.5 * FS, weight="bold", color=TINTA, pad=10)
    cab = ["Turma", "Vagas", "Inscritas", "Concluintes", "Alerta"]
    linhas = []
    for _, r in t.iterrows():
        nome = f"{r.municipio if isinstance(r.municipio, str) else 'Sem município'} · {r.data:%m/%Y}"
        al = "concluintes > vagas" if r.concluintes > r.vagas else ("sem inscritas" if pd.isna(r.inscritos) else "—")
        if pd.isna(r.concluintes): al = "sem inscritas/concluintes"
        f = lambda v: "—" if pd.isna(v) else f"{int(v)}"
        linhas.append([nome, f(r.vagas), f(r.inscritos), f(r.concluintes), al])
    tab = ax.table(cellText=linhas, colLabels=cab, loc="upper left", cellLoc="left", colLoc="left",
                   colWidths=[0.36, 0.09, 0.12, 0.15, 0.28], bbox=[0, 0, 1, 0.92])
    tab.auto_set_font_size(False); tab.set_fontsize(9.5 * FS)
    for (i, j), c in tab.get_celld().items():
        c.set_edgecolor(GRADE); c.visible_edges = "B"
        if i == 0: c.set_text_props(weight="bold", color=TINTA); c.visible_edges = "B"; c.set_edgecolor(SEC)
        elif j == 4 and linhas[i - 1][4] != "—": c.set_text_props(color=ALERTA)
    _pendente(fig, [0.66, 0.08, 0.31, 0.56], "Frequência e evasão",
              "Presença de cada participante por aula,\ncom alerta quando a frequência cai\nabaixo do mínimo para certificação.\n\n"
              "Depende da lista de presença padronizada\n(etapa 3 do MIMA-ED).")
    return fig
