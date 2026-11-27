// Menu lateral, botão copiar, checklists com progresso e gabaritos na impressão.
const MODULOS = [
  ["Fundamentos", [[1, "Introdução e ambiente"], [2, "Obtenção de dados"], [3, "Power Query"]]],
  ["Modelo e cálculo", [[4, "Modelagem de dados"], [5, "DAX: fundamentos"], [6, "DAX intermediário"]]],
  ["Relatórios", [[7, "Visualizações e filtros"], [8, "Design e storytelling"], [9, "Interatividade"]]],
  ["Produção e projetos", [[10, "Power BI Service"], [11, "Nível avançado"], [12, "Projetos de PCP e Estoque"]]],
];
const arquivoDe = n => `modulo-${String(n).padStart(2, "0")}.html`;
const ORDEM = [["index.html", "Início"],
  ...MODULOS.flatMap(([, itens]) => itens.map(([n, t]) => [arquivoDe(n), `Módulo ${n}: ${t}`])),
  ["apendices.html", "Apêndices"]];

(function () {
  const pagina = location.pathname.split("/").pop() || "index.html";
  const nav = document.querySelector("nav.lateral");
  const secoes = [...document.querySelectorAll("main h2[id]")]
    .map(h => `<a href="#${h.id}">${h.textContent}</a>`).join("");
  const sub = `<div class="secoes">${secoes}</div>`;
  const link = (href, texto) => {
    const atual = href === pagina;
    return `<a href="${href}"${atual ? ' class="atual"' : ""}>${texto}</a>${atual ? sub : ""}`;
  };
  let html = '<div class="marca">Power BI para<br>PCP e Estoque</div>' + link("index.html", "Início");
  for (const [fase, itens] of MODULOS) {
    html += `<div class="fase">${fase}</div>`;
    for (const [n, titulo] of itens) html += link(arquivoDe(n), `${n}. ${titulo}`);
  }
  html += '<div class="fase">Apoio</div>' + link("apendices.html", "Apêndices") + link("guia-instrutor.html", "Guia do instrutor");
  nav.innerHTML = html;

  const rodape = document.querySelector(".rodape");
  if (rodape) {
    const i = ORDEM.findIndex(([a]) => a === pagina);
    const ant = i > 0 ? `<a href="${ORDEM[i - 1][0]}">← ${ORDEM[i - 1][1]}</a>` : "<span></span>";
    const prox = i >= 0 && i < ORDEM.length - 1 ? `<a href="${ORDEM[i + 1][0]}">${ORDEM[i + 1][1]} →</a>`
      : i < 0 ? '<a href="index.html">Início</a>' : "<span></span>";
    rodape.innerHTML = ant + prox;
  }

  document.querySelectorAll("pre").forEach(pre => {
    const caixa = document.createElement("div");
    caixa.className = "codigo";
    pre.replaceWith(caixa);
    const botao = document.createElement("button");
    botao.className = "copiar";
    botao.textContent = "Copiar";
    botao.onclick = () => navigator.clipboard.writeText(pre.textContent)
      .then(() => { botao.textContent = "Copiado ✓"; })
      .catch(() => { botao.textContent = "Selecione e use Ctrl+C"; })
      .finally(() => setTimeout(() => { botao.textContent = "Copiar"; }, 1800));
    caixa.append(pre, botao);
  });

  const ler = k => { try { return localStorage.getItem(k) === "1"; } catch { return false; } };
  const gravar = (k, v) => { try { localStorage.setItem(k, v ? "1" : "0"); } catch { /* sem armazenamento */ } };
  document.querySelectorAll("ul.check").forEach((lista, i) => {
    const info = document.createElement("p");
    info.className = "progresso";
    lista.before(info);
    const caixas = [];
    [...lista.children].forEach((li, j) => {
      const chave = `pbi-pcp:${pagina}:${i}:${j}`;
      li.innerHTML = `<label><input type="checkbox"><span>${li.innerHTML}</span></label>`;
      const c = li.querySelector("input");
      c.checked = ler(chave);
      c.onchange = () => { gravar(chave, c.checked); contar(); };
      caixas.push(c);
    });
    const contar = () => { info.textContent = `Progresso: ${caixas.filter(c => c.checked).length} de ${caixas.length}`; };
    contar();
  });

  let fechados = [];
  addEventListener("beforeprint", () => {
    fechados = [...document.querySelectorAll("details:not([open])")];
    fechados.forEach(d => { d.open = true; });
  });
  addEventListener("afterprint", () => fechados.forEach(d => { d.open = false; }));
})();
