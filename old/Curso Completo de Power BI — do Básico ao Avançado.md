# Curso Completo de Power BI — do Básico ao Avançado

Nov 26, 2026 · @Marcos Corazza

Este curso leva uma pessoa que nunca abriu o Power BI até a construção de dashboards gerenciais completos, publicados e atualizados automaticamente. São 12 módulos em ordem de dependência: cada um usa o que o anterior ensinou, então a ordem não deve ser trocada.

## Como usar este curso

### Para quem é

- **Você (instrutor):** use como roteiro de aula. Cada módulo traz o que explicar, o que fazer na tela e o que cobrar de volta.
- **Sua esposa (aluna):** use como apostila. Dá para estudar sozinha, na ordem, fazendo todos os exercícios.

### Método de ensino sugerido

Para quem ensina, a regra que mais funciona é **20% explicar, 80% fazer**. Em cada tópico, siga quatro passos:

1. **Mostrar:** você faz na tela enquanto ela observa, narrando o porquê de cada clique.
2. **Fazer junto:** ela repete no computador dela, com você ao lado.
3. **Fazer sozinha:** ela refaz o exercício do módulo sem olhar a apostila.
4. **Explicar de volta:** ela explica para você o que fez. Se conseguir explicar, aprendeu.

Três hábitos evitam a maior parte da frustração de quem ensina em casa:

- Uma sessão tem **um conceito novo**, no máximo dois. Mais que isso vira decoreba.
- Quando ela errar, pergunte *"o que você esperava que acontecesse?"* antes de corrigir. O erro quase sempre revela o conceito mal entendido.
- Todo módulo termina com um **entregável salvo** (um arquivo .pbix). Assim ela tem progresso visível e pode voltar atrás se algo quebrar.

### Pré-requisitos

| Item | Detalhe |
| --- | --- |
| Computador | Windows 10 ou 11, 8 GB de RAM no mínimo (16 GB é o ideal). O Power BI Desktop não roda em macOS nem Linux. |
| Programa | Power BI Desktop, gratuito, instalado pela Microsoft Store ou pelo instalador do site da Microsoft. |
| Conta | Para publicar (Módulo 10) é preciso uma conta Microsoft **corporativa ou escolar**. Conta pessoal (Outlook, Hotmail, Gmail) não serve para o Power BI Service. |
| Conhecimento prévio | Excel básico: abas, tabelas, fórmulas SOMA e SE. Quem já usa PROCV e tabela dinâmica aprende bem mais rápido. |

### Plano de aulas sugerido

O ritmo abaixo supõe 2 encontros por semana de 1h30 mais 2 horas de prática solo. Ajustem à vontade: o importante é a constância, não a velocidade.

| Fase | Módulos | Semanas | Resultado ao final |
| --- | --- | --- | --- |
| 1. Fundamentos | 1, 2, 3 | 1 a 3 | Importa e limpa dados de várias fontes |
| 2. Modelo e cálculo | 4, 5, 6 | 4 a 8 | Modela em estrela e escreve medidas DAX |
| 3. Relatórios | 7, 8, 9 | 9 a 12 | Monta dashboards bonitos e interativos |
| 4. Produção | 10, 11 | 13 a 15 | Publica, atualiza e otimiza |
| 5. Projetos | 12 | 16 a 18 | Entrega dashboards gerenciais completos |

### Base de dados de prática

Todos os exercícios usam a mesma base fictícia, de uma rede de lojas de eletrônicos e acessórios. Ela acompanha este curso no arquivo **BaseCurso\_PowerBI.xlsx**, com estas abas:

| Aba | Tipo | O que contém |
| --- | --- | --- |
| fVendas | Fato | Uma linha por item vendido: data, produto, cliente, loja, vendedor, quantidade, preço, desconto, custo |
| dProdutos | Dimensão | Produto, categoria, subcategoria, marca, preço de lista |
| dClientes | Dimensão | Cliente, segmento, cidade, estado |
| dLojas | Dimensão | Loja, cidade, estado, região, tipo (física ou online) |
| dVendedores | Dimensão | Vendedor, loja, data de admissão |
| fMetas | Fato | Meta mensal de vendas por loja |

O arquivo **Exercicio\_Limpeza\_Power\_Query.xlsx** traz dados propositalmente sujos para o Módulo 3.

> Se preferir, use dados reais do trabalho dela. Aprender com dados que ela conhece torna tudo mais concreto. Só evite dados sensíveis em arquivos que serão publicados.

## Módulo 1 — Introdução ao Power BI e ao ambiente de trabalho

Ao fim deste módulo, a aluna instalou e configurou o Power BI Desktop, entende para que serve cada parte do ecossistema e já montou um primeiro gráfico. A meta aqui não é dominar nada: é perder o medo da tela e ganhar a primeira vitória rápida.

### 1.1 O que é BI e o que o Power BI faz

**Business Intelligence (BI)** é o processo de transformar dados espalhados (planilhas, sistemas, bancos) em informação que ajuda a decidir. O Power BI é a ferramenta da Microsoft para isso. Pense nele como um Excel que aprendeu a lidar com milhões de linhas, juntar várias fontes e gerar painéis interativos.

O ecossistema tem três peças principais:

| Peça | O que é | Quem usa | Custo |
| --- | --- | --- | --- |
| **Power BI Desktop** | Programa para Windows onde o relatório é construído | Quem cria | Gratuito |
| **Power BI Service** | Site (app.powerbi.com) onde o relatório é publicado, compartilhado e atualizado | Quem cria e quem consome | Exige licença para compartilhar (Pro, PPU ou capacidade Fabric) |
| **Power BI Mobile** | Aplicativo de celular e tablet para ver relatórios | Quem consome | Gratuito o app; o acesso depende da licença |

Os preços e as regras de licenciamento mudam com frequência. Antes de decidir qualquer compra, confirme na página oficial de preços da Microsoft.

### 1.2 O fluxo de trabalho: as cinco etapas

Todo projeto de Power BI segue a mesma sequência. Os módulos deste curso estão ordenados exatamente assim:

1. **Obter dados** (Módulo 2): conectar nas fontes.
2. **Transformar** (Módulo 3): limpar e organizar no Power Query.
3. **Modelar** (Módulos 4 a 6): relacionar tabelas e criar cálculos em DAX.
4. **Visualizar** (Módulos 7 a 9): montar gráficos e páginas.
5. **Publicar e manter** (Módulo 10): enviar ao Service e agendar atualizações.

Uma frase vale ser repetida ao longo do curso: **a qualidade do dashboard é decidida nas etapas 2 e 3, não na 4.** Gráfico bonito sobre dado mal modelado dá número errado com aparência profissional, que é o pior cenário possível.

### 1.3 Vocabulário essencial

| Termo | Significado simples |
| --- | --- |
| **Relatório** | Arquivo com uma ou mais páginas de visuais. É o que se constrói no Desktop. |
| **Modelo semântico** | O conjunto de tabelas, relacionamentos e medidas por trás do relatório. Antes chamava-se "conjunto de dados" (*dataset*); você verá os dois nomes em materiais antigos. |
| **Visual** | Cada elemento da página: gráfico, cartão, tabela, segmentação. |
| **Página** | Uma "folha" do relatório, como uma aba do Excel. |
| **Dashboard (painel)** | No Service, tem sentido técnico: uma tela única com blocos fixados de vários relatórios. No dia a dia, quase todo mundo chama qualquer relatório gerencial de "dashboard". Neste curso usamos a palavra no sentido popular. |
| **.pbix** | A extensão do arquivo do Power BI Desktop. Guarda dados, modelo e visuais juntos. |

### 1.4 Instalação e primeira configuração

1. Abra a **Microsoft Store**, pesquise "Power BI Desktop" e instale. A versão da Store se atualiza sozinha. A Microsoft lança uma versão nova todo mês, e versões antigas deixam de receber correções.
2. Abra o programa e feche a tela de boas-vindas.
3. Vá em **Arquivo > Opções e configurações > Opções**.
4. Em **Carregamento de dados**, desmarque a opção de **data/hora automática para novos arquivos**. Ela cria tabelas de calendário ocultas que engordam o arquivo e atrapalham a inteligência de tempo. No Módulo 4 você criará sua própria tabela calendário, que é o jeito profissional.
5. Em **Configurações regionais**, confirme o idioma de importação como **Português (Brasil)**. Isso evita que datas como 03/04/2025 sejam lidas como março em vez de abril.
6. Ainda em Opções, confira se o **idioma do aplicativo** é o que ela prefere. Em português, os botões aparecem traduzidos, mas as funções DAX e M continuam em inglês.

> **Sobre o separador nas fórmulas DAX:** desde maio de 2020 o Power BI Desktop usa por padrão vírgula entre argumentos e ponto como decimal, independentemente do idioma do Windows ([SQLBI](https://sqlbi.com/blog/marco/2020/05/20/standard-dax-separators-in-power-bi-desktop)). Este curso segue esse padrão. Se a instalação dela sublinhar fórmulas corretas em vermelho, abra Opções > Configurações regionais. Se houver ali uma seção "Separadores DAX" com a opção localizada ligada, o programa espera ponto e vírgula entre os argumentos e vírgula nos decimais. Desligue-a para seguir o padrão deste curso.

### 1.5 Tour pela interface

Abra um arquivo em branco. A tela tem cinco áreas. Peça que ela as aponte com o mouse, uma por uma:

- **Faixa de opções** (topo): comandos por guia (Início, Inserir, Modelagem, Exibir, Ajuda).
- **Barra lateral esquerda**, com os modos de exibição:
  - **Relatório:** onde os visuais são montados.
  - **Tabela:** mostra os dados linha por linha, para conferir.
  - **Modelo:** mostra as tabelas e os relacionamentos entre elas.
  - **Consulta DAX:** editor para testar fórmulas e consultas.
  - **TMDL:** exibe o modelo como código-texto (uso avançado, Módulo 11).
- **Tela de design** (centro): a página em branco onde os visuais ficam.
- **Painel Visualizações** (direita): escolhe o tipo de visual e define quais campos vão em cada área (eixo X, valores, legenda).
- **Painel Dados** (direita, ao lado): lista as tabelas e colunas do modelo.
- **Painel Filtros:** filtros aplicados a um visual, à página ou ao relatório inteiro.

As guias de páginas ficam embaixo, como as abas do Excel.

### 1.6 Exercício: o primeiro gráfico em 15 minutos

O objetivo é sentir o ciclo completo, mesmo sem entender tudo. Explique que cada passo será estudado em detalhe depois.

1. Em **Início > Obter dados > Excel**, escolha o arquivo BaseCurso\_PowerBI.xlsx.
2. Marque as abas **fVendas** e **dProdutos** e clique em **Carregar**.
3. No painel Dados, expanda fVendas e arraste **Quantidade** para a tela. Surge uma coluna. Troque o visual por **Cartão** no painel Visualizações.
4. Clique em uma área vazia da tela. Arraste **Categoria** (de dProdutos) e **Quantidade** (de fVendas). Escolha **Gráfico de barras empilhadas**.
5. Clique no gráfico e passe o mouse sobre as barras. Clique em uma barra e observe o cartão mudar: essa é a **interatividade**, a grande marca do Power BI.
6. Salve em **Arquivo > Salvar como**, com o nome `Modulo01_PrimeiroRelatorio.pbix`.

Pergunta para a aluna responder em voz alta: *por que o cartão mudou quando eu cliquei na barra?* Resposta: o clique aplica um filtro de categoria sobre toda a página, e o cartão recalcula a quantidade só para aquela categoria. Esse conceito, o **contexto de filtro**, será o coração do Módulo 5.

### Checklist de domínio

- [ ] Explico a diferença entre Desktop, Service e Mobile.
- [ ] Cito as cinco etapas do fluxo de trabalho.
- [ ] Sei alternar entre as exibições Relatório, Tabela e Modelo.
- [ ] Sei onde ficam os painéis Dados, Visualizações e Filtros.
- [ ] Salvei meu primeiro arquivo .pbix.

### Erros comuns

- Tentar instalar no Mac. O Desktop é só para Windows; no Mac, a alternativa é uma máquina virtual ou o Power BI Service pelo navegador, que tem recursos limitados de modelagem.
- Achar que o arquivo .pbix é só "a planilha de origem". Ele guarda uma **cópia** dos dados importados. Se a planilha mudar, é preciso atualizar (botão **Atualizar** no Início).
- Misturar "relatório" e "dashboard" e se confundir com a documentação da Microsoft. Veja a tabela de vocabulário acima.

## Módulo 2 — Obtenção de dados

Ao fim deste módulo, a aluna conecta o Power BI a planilhas, arquivos de texto, pastas inteiras, páginas da web e bancos de dados, e sabe escolher entre importar os dados ou consultá-los ao vivo. Quase todo projeto real começa aqui, e uma conexão mal planejada gera dor de cabeça na hora de atualizar.

### 2.1 Conceitos básicos

- **Fonte de dados:** o lugar onde a informação mora (uma planilha, um ERP, uma API).
- **Conector:** o "adaptador" que o Power BI usa para falar com cada tipo de fonte. Existem centenas.
- **Consulta:** o resultado da conexão. Cada consulta vira uma tabela no modelo.

O caminho é sempre **Início > Obter dados**. A janela mostra os conectores por categoria. Os mais usados no dia a dia:

| Conector | Quando usar |
| --- | --- |
| **Pasta de Trabalho do Excel** | Planilhas de controle, bases mantidas manualmente |
| **Texto/CSV** | Exportações de sistemas (ERP, CRM, e-commerce) |
| **Pasta** | Vários arquivos com a mesma estrutura (um por mês, por filial) |
| **SharePoint / OneDrive** | Arquivos na nuvem, essenciais para atualização automática |
| **Web** | Tabelas em páginas e APIs que devolvem JSON |
| **SQL Server, PostgreSQL, MySQL** | Bancos de dados corporativos |
| **OData / Dataverse** | Sistemas Microsoft e muitas aplicações de negócio |

### 2.2 Importar ou DirectQuery: a decisão mais importante

Quando a fonte é um banco de dados, o Power BI pergunta como conectar. Essa escolha afeta velocidade, atualização e o que é possível fazer em DAX.

| Modo | Como funciona | Vantagens | Desvantagens |
| --- | --- | --- | --- |
| **Importar** | Copia os dados para dentro do arquivo | Muito rápido, todo o DAX funciona, vale para qualquer fonte | Dados são um retrato do momento da última atualização; limite de tamanho do modelo |
| **DirectQuery** | Deixa os dados na fonte e consulta a cada clique | Dados quase em tempo real, bases enormes | Mais lento, depende do banco, com limitações no DAX e no Power Query |
| **Dual** | A tabela se comporta como Importar ou DirectQuery conforme a necessidade | Bom para dimensões em modelos mistos | Uso avançado |
| **Conexão ativa** | Usa um modelo semântico já publicado, sem criar outro | Uma única versão da verdade para a empresa toda | Não permite alterar o modelo |

**Regra prática:** comece sempre com **Importar**. Só vá para DirectQuery se os dados não cabem no modelo ou se a exigência de tempo real for do negócio, e não um capricho.

### 2.3 Passo a passo: importar o Excel

1. **Início > Obter dados > Pasta de Trabalho do Excel**, e escolha BaseCurso\_PowerBI.xlsx.
2. A janela **Navegador** lista as abas e as tabelas do arquivo. Clique em cada uma para ver uma prévia.
3. Marque as seis abas: fVendas, dProdutos, dClientes, dLojas, dVendedores e fMetas.
4. Aqui há duas escolhas:
   - **Carregar:** coloca os dados direto no modelo, sem tratamento.
   - **Transformar dados:** abre o Power Query para limpar antes de carregar.
5. Em dados reais, **prefira sempre Transformar dados**. Carregar direto só serve para bases já perfeitas, que quase não existem. Nesta base, escolha Transformar dados e feche o Power Query com **Fechar e Aplicar**.

Dica de Excel: dados dentro de uma **Tabela do Excel** (Ctrl+T, com nome) são mais seguros que um intervalo solto. Se linhas forem adicionadas, a tabela cresce e o Power BI enxerga tudo. Um intervalo solto pode deixar linhas novas de fora.

### 2.4 Passo a passo: arquivos CSV

1. **Obter dados > Texto/CSV** e escolha o arquivo.
2. A prévia mostra três ajustes importantes:
   - **Origem do arquivo:** use **UTF-8** para arquivos modernos. Se aparecerem símbolos estranhos no lugar de acentos (como "Ã§" no lugar de "ç"), troque para **1252: Europeu Ocidental (Windows)**.
   - **Delimitador:** em arquivos brasileiros costuma ser **ponto e vírgula**, porque a vírgula é o separador decimal.
   - **Detecção de tipos de dados:** deixe em "com base nas primeiras 200 linhas" por enquanto.
3. Clique em **Transformar dados** para conferir os números e as datas antes de carregar.

### 2.5 Passo a passo: combinar uma pasta inteira

Este é um dos recursos mais valiosos para quem recebe um arquivo novo todo mês. Em vez de copiar e colar planilhas, você aponta para a pasta, e o Power BI empilha tudo, inclusive os arquivos futuros.

1. Guarde todos os arquivos num único diretório. Para o exercício, use a pasta **VendasMensais**, com um CSV por mês de 2025.
2. **Obter dados > Pasta**, e informe o caminho.
3. Clique em **Combinar > Combinar e transformar dados**.
4. Escolha o arquivo de exemplo (o primeiro) e confirme o delimitador.
5. O Power BI cria automaticamente: uma consulta de exemplo, uma função de transformação e uma consulta final com tudo empilhado. Não apague nenhuma delas.
6. Confira que existe uma coluna **Source.Name** com o nome do arquivo de origem. Ela é útil para rastrear de onde veio cada linha.

Regra de ouro da pasta: **todos os arquivos devem ter as mesmas colunas, com os mesmos nomes e na mesma ordem.** Um arquivo com coluna renomeada quebra a combinação.

### 2.6 Passo a passo: web e APIs

- **Tabela em página da web:** **Obter dados > Web**, cole o endereço. O Navegador lista as tabelas encontradas. Funciona bem em páginas simples, como cotações e tabelas de referência.
- **API que devolve JSON:** use o mesmo conector. O resultado chega como uma lista de registros; clique em **Para a Tabela** e depois no ícone de expandir de cada coluna. Muitas APIs públicas brasileiras (IBGE, Banco Central) funcionam assim.
- Sites que exigem login ou carregam dados por JavaScript normalmente **não** funcionam com esse conector. Nesses casos, procure uma API oficial.

### 2.7 Passo a passo: bancos de dados (SQL Server como exemplo)

1. **Obter dados > SQL Server**.
2. Informe o **servidor** e, se quiser, o **banco de dados**. Deixe em **Importar**.
3. Na primeira conexão, o Power BI pede as **credenciais**. Escolha o tipo (Windows, Banco de dados ou conta Microsoft) conforme orientação do administrador.
4. No Navegador, escolha **tabelas ou views**, não consultas SQL digitadas à mão. Views feitas pelo time de TI são o cenário ideal.
5. Evite a caixa "Instrução SQL" no começo. Ela funciona, mas desativa recursos de otimização do Power Query (o *query folding*, tratado no Módulo 11).

### 2.8 Credenciais, privacidade e caminhos

Três pontos que causam quase todos os erros de atualização no futuro:

- **Credenciais:** ficam em **Arquivo > Opções > Configurações da fonte de dados**. Se a senha mudar ou a permissão for removida, a atualização falha.
- **Níveis de privacidade:** ao combinar fontes diferentes, o Power BI pergunta se cada uma é Pública, Organizacional ou Privada. Isso evita vazar dados de uma fonte para outra. Em dados internos, use **Organizacional**.
- **Caminhos locais:** um arquivo em `C:\Users\...` só é atualizável enquanto o computador estiver ligado e, depois de publicado, exige um *gateway* (Módulo 10). Arquivos no **SharePoint ou OneDrive corporativo** se atualizam sem gateway. Planeje isso desde o início.

### 2.9 Boas práticas desde o primeiro dia

- Nomeie as consultas com padrão: **f** para tabelas fato (fVendas) e **d** para dimensões (dProdutos). O Módulo 4 explica o porquê.
- Traga só as colunas e linhas de que precisa. Cada coluna extra é peso na memória.
- Use **parâmetros** para o caminho da pasta (Power Query > Gerenciar Parâmetros). Assim, para mudar de computador, altera-se um valor só.
- Anote a origem de cada tabela em uma página de documentação do relatório.

### Exercício do Módulo 2

1. Importe as seis abas de BaseCurso\_PowerBI.xlsx, escolhendo **Transformar dados**.
2. Em outro arquivo, importe a pasta **VendasMensais** e confirme que o total de linhas é a soma dos 12 arquivos.
3. Crie um parâmetro chamado `CaminhoPasta` com o endereço da pasta e use-o na consulta da pasta.
4. Salve como `Modulo02_Importacao.pbix`.

### Checklist de domínio

- [ ] Explico a diferença entre Importar e DirectQuery e sei dizer quando usar cada um.
- [ ] Importei Excel, CSV e uma pasta inteira.
- [ ] Resolvo acentos quebrados trocando a codificação do arquivo.
- [ ] Sei onde ficam as credenciais e os níveis de privacidade.
- [ ] Entendo por que arquivos no SharePoint são melhores que no computador pessoal.

### Erros comuns

- Clicar em **Carregar** sem olhar os dados. O erro aparece três módulos depois, quando o total não bate.
- Mover ou renomear o arquivo de origem. A consulta guarda o caminho; ao mudar, ela quebra com o erro "arquivo não encontrado".
- Esquecer que o Power BI guarda uma cópia. Aluna alterou a planilha, abriu o relatório, não viu mudança: faltou clicar em **Atualizar**.

## Módulo 3 — Power Query: limpeza e transformação de dados

Ao fim deste módulo, a aluna transforma uma base bagunçada em tabelas limpas, tipadas e combinadas, usando só cliques, e entende que cada clique fica gravado como uma etapa que se repete sozinha a cada atualização. Este é o módulo que mais economiza horas na vida real: profissionais de dados gastam grande parte do tempo exatamente aqui.

### 3.1 O que é o Power Query

O **Power Query** é o editor de transformação de dados do Power BI (o mesmo motor existe no Excel, na guia Dados). Para abri-lo: **Início > Transformar dados**.

A melhor metáfora para explicar: **é um gravador de macro que não quebra.** Cada ação (remover coluna, trocar tipo, filtrar) vira uma linha na lista **Etapas Aplicadas**. Quando os dados forem atualizados, o Power BI refaz todas as etapas, em ordem, sobre os dados novos. A aluna faz a limpeza uma vez; ela se repete para sempre.

A tela tem quatro áreas:

- **Consultas** (esquerda): a lista de tabelas.
- **Visualização de dados** (centro): a tabela como ela está na etapa selecionada.
- **Configurações da Consulta** (direita): nome da consulta e **Etapas Aplicadas**. Clicar em uma etapa mostra os dados naquele ponto, e o ícone ❌ à esquerda apaga a etapa.
- **Barra de fórmulas** (topo): mostra o código da etapa na linguagem **M**. Se não aparecer, ative em **Exibir > Barra de fórmulas**. Por ora, só olhe; o M volta no Módulo 11.

### 3.2 Conheça seus dados antes de mexer

Em **Exibir**, ative três opções e deixe-as ligadas sempre:

- **Qualidade da coluna:** faixa colorida acima de cada coluna com % de válidos, erros e vazios.
- **Distribuição da coluna:** mini histograma que mostra valores distintos e únicos.
- **Perfil da coluna:** painel com estatísticas (mínimo, máximo, média, contagem). Mude o rodapé para **Perfil da coluna com base no conjunto de dados inteiro**, porque o padrão olha só as primeiras 1.000 linhas.

Dica de ensino: antes de qualquer limpeza, peça que ela descreva em voz alta o que está errado. Diagnosticar primeiro evita transformar o que já está certo.

### 3.3 Cabeçalhos e tipos de dados

- Se a primeira linha de dados está virando valor em vez de nome de coluna, use **Transformar > Usar a Primeira Linha como Cabeçalhos**.
- Se há linhas de título acima do cabeçalho, use **Remover Linhas > Remover Linhas Superiores** antes.

**Tipos de dados** merecem atenção especial, porque um tipo errado quebra cálculos e ordenações. O ícone ao lado do nome de cada coluna mostra o tipo atual:

| Tipo | Ícone | Use para | Armadilha |
| --- | --- | --- | --- |
| Número inteiro | 123 | Quantidades, códigos numéricos de contagem | Não aceita casas decimais |
| Número decimal | 1.2 | Medidas, percentuais | Pequenos erros de arredondamento em dinheiro |
| **Moeda fixa** | $ | **Valores monetários** | Usa 4 casas decimais exatas, o ideal para dinheiro |
| Data | calendário | Só a data | Datas em texto precisam ser convertidas |
| Data/hora | calendário com relógio | Registro de momento | Atrapalha relacionamentos com a tabela calendário |
| Texto | ABC | Nomes, códigos como CPF e CEP | Códigos com zeros à esquerda devem ficar como texto |
| Verdadeiro/Falso | caixa | Sim ou não |  |

Quando o formato do arquivo é brasileiro ("1.234,56" ou "31/12/2025"), converta usando **Alterar Tipo > Usando Localidade** e escolha **Português (Brasil)**. Sem isso, "1.234,56" pode virar erro ou 1,23456.

### 3.4 Ferramentas de limpeza (Transformar)

| Problema | Ferramenta | Onde |
| --- | --- | --- |
| Linhas duplicadas | Remover Duplicatas | Clique com o direito no cabeçalho da coluna-chave |
| Linhas vazias ou de total | Remover Linhas Vazias, Remover Linhas Inferiores, filtro | Faixa Inicio > Remover Linhas |
| Colunas desnecessárias | **Escolher Colunas** (melhor que Remover) | Início > Gerenciar Colunas |
| Espaços sobrando | **Formatar > Cortar** (remove espaços nas pontas) e **Limpar** (remove caracteres invisíveis) | Transformar > Formatar |
| Caixa inconsistente ("São paulo", "SÃO PAULO") | **Formatar > Colocar Cada Palavra em Maiúscula** | Transformar > Formatar |
| Valor escrito de vários jeitos ("SP", "S.Paulo") | **Substituir Valores** | Clique com o direito na coluna |
| Células vazias que deveriam repetir o de cima | **Preencher > Para Baixo** | Transformar > Preencher |
| Texto juntando duas informações | **Dividir Coluna** por delimitador | Transformar > Dividir Coluna |
| "-", "N/A", "s/d" no lugar de vazio | Substituir por `null` | Substituir Valores |

**Escolher Colunas versus Remover Colunas:** Escolher guarda uma lista do que você quer. Se a fonte ganhar uma coluna nova no futuro, ela não entra por acidente. Remover guarda o que você não quer, e colunas novas passam sem aviso.

### 3.5 Transformar a estrutura: dinamizar e remover dinamização

Este é o conceito que separa iniciantes de quem domina o Power Query. Muitas planilhas de controle têm uma coluna por mês:

| Loja | Jan | Fev | Mar |
| --- | --- | --- | --- |
| Centro | 100 | 120 | 90 |

Para o Power BI, esse formato é ruim: não dá para fazer um gráfico por mês nem filtrar por mês. O formato certo é **estreito**, com uma linha por loja e mês:

| Loja | Mês | Valor |
| --- | --- | --- |
| Centro | Jan | 100 |
| Centro | Fev | 120 |

Para chegar lá: selecione a coluna **Loja**, clique com o direito e escolha **Remover Dinamização de Outras Colunas**. Renomeie as colunas resultantes (Atributo vira Mês, Valor continua Valor). Regra para decorar: **se os nomes das colunas são valores (meses, anos, produtos), é preciso fazer unpivot.**

### 3.6 Criar novas colunas

- **Coluna Condicional** (Adicionar Coluna): monta um "se... então... senão" por cliques. Exemplo: se Valor ≥ 1000, "Alto", senão "Baixo".
- **Coluna de Exemplos:** você digita o resultado esperado em algumas linhas e o Power Query descobre a regra. Ótimo para extrair parte de texto.
- **Coluna Personalizada:** fórmula livre em M. Alguns exemplos:

```
[Quantidade] * [PrecoUnitario]
if [Valor] >= 1000 then "Alto" else "Baixo"
Text.Upper([Estado])
```

Observe que em colunas personalizadas os nomes entre colchetes são **colunas da mesma linha**. Diferente do DAX, que se verá no Módulo 5, o M diferencia maiúsculas de minúsculas: `text.upper` dá erro, `Text.Upper` funciona.

### 3.7 Combinar tabelas: mesclar e acrescentar

São duas operações completamente diferentes. Ensine com este truque: **acrescentar é empilhar (mais linhas); mesclar é emparelhar (mais colunas).**

| Operação | O que faz | Exemplo | Equivalente no Excel |
| --- | --- | --- | --- |
| **Acrescentar Consultas** | Empilha tabelas com as mesmas colunas | Vendas de 2024 + Vendas de 2025 | Copiar e colar embaixo |
| **Mesclar Consultas** | Junta colunas de outra tabela por uma chave | Trazer o nome do produto para a tabela de vendas | PROCV / PROCX |

Tipos de junção em Mesclar:

- **Externa esquerda** (a mais usada): mantém todas as linhas da primeira tabela e traz o que casar da segunda.
- **Interna:** só linhas que existem nas duas.
- **Anti-esquerda:** linhas da primeira que **não** têm par na segunda. Excelente para achar cadastros faltando.

Se você vai montar um modelo em estrela (Módulo 4), na maioria dos casos **não** precisa mesclar dimensões dentro da tabela de vendas. Os relacionamentos fazem esse trabalho de forma mais leve.

### 3.8 Agrupar por

**Transformar > Agrupar Por** resume linhas, como uma tabela dinâmica: por exemplo, soma de vendas por loja e mês. Use com parcimônia. Resumir antes da hora tira detalhe que o relatório poderá precisar. Em geral, mantenha os dados no nível mais detalhado e deixe o DAX resumir.

### 3.9 Organização e boas práticas

- **Renomeie as etapas** importantes (clique com o direito > Renomear). Seis meses depois, "Substituído Valor1" não diz nada.
- **Ordem importa.** Filtre linhas e remova colunas cedo, para o resto trabalhar com menos dados. Deixe a conversão de tipos para depois dos ajustes de texto.
- **Referenciar x Duplicar:** com o direito em uma consulta, *Duplicar* copia todas as etapas; *Referenciar* cria uma nova consulta que parte do resultado da primeira. Prefira Referenciar, para que o tratamento comum fique em um lugar só.
- **Desabilite a carga** de consultas intermediárias (direito > desmarcar *Habilitar carga*). Elas ficam em itálico e não ocupam espaço no modelo.
- **Agrupe consultas em pastas** (direito > Mover para o Grupo): Fontes, Transformação, Modelo.
- Nunca use **Substituir Erros** sem entender a causa. Erros são avisos de que algo está errado nos dados de origem.

### Exercício do Módulo 3

Use o arquivo **Exercicio\_Limpeza\_Power\_Query.xlsx**, que tem três abas com problemas intencionais. Resolva cada uma em uma consulta separada:

| Aba | Problemas escondidos | Meta |
| --- | --- | --- |
| **Vendas\_Sujo** | 3 linhas de título antes do cabeçalho; datas em dois formatos; valores como texto ("R$ 1.234,56"); linhas duplicadas; linhas vazias; linha de total no fim; cidades com caixa e espaços inconsistentes; "-" no lugar de vazio | Tabela limpa com tipos corretos: Data como data, Valor como moeda fixa |
| **Metas\_Largo** | Meses em colunas (Jan a Dez) por loja | Tabela estreita com colunas Loja, Mês, Meta |
| **Clientes\_Cadastro** | Coluna "Endereço" no formato "Rua, Número - Cidade/UF" | Colunas separadas Rua, Número, Cidade e UF |

Bônus: crie uma coluna condicional **Faixa de Valor** (Baixo, Médio, Alto) na consulta de vendas. Salve como `Modulo03_PowerQuery.pbix`.

Prova de que ela aprendeu: peça que adicione uma linha nova na aba de origem, clique em **Atualizar** e veja a linha aparecer já tratada, sem refazer nada.

### Checklist de domínio

- [ ] Explico o que são as Etapas Aplicadas e por que não preciso repetir o tratamento.
- [ ] Ativei a qualidade e a distribuição das colunas.
- [ ] Converto datas e valores brasileiros usando a localidade.
- [ ] Sei quando fazer unpivot.
- [ ] Diferencio Acrescentar (empilhar) e Mesclar (emparelhar).
- [ ] Sei desabilitar a carga de consultas intermediárias.

### Erros comuns

- **Tipos de dados no começo:** o Power Query cria uma etapa "Tipo Alterado" automática logo após a promoção de cabeçalho; se a data estiver em texto, ela vira erro antes de você tratar. Apague essa etapa automática e converta só no fim.
- **Remover duplicatas na coluna errada:** remove linhas diferentes que compartilham só aquela coluna. Selecione todas as colunas que definem a duplicidade.
- **Esquecer de aplicar:** as mudanças só chegam ao relatório depois de **Fechar e Aplicar**.

## Módulo 4 — Modelagem de dados

Ao fim deste módulo, a aluna monta um modelo em estrela com relacionamentos corretos e uma tabela calendário própria. A modelagem é o alicerce de tudo o que vem depois: com um bom modelo, o DAX fica curto e os números batem; com um modelo ruim, cada fórmula vira gambiarra.

### 4.1 Por que não usar uma planilha gigante

No Excel é comum guardar tudo em uma tabela só: cada linha de venda repete o nome do produto, a categoria, a cidade do cliente. Isso gera três problemas:

- **Redundância:** o texto "Notebook Gamer" aparece milhares de vezes, e o arquivo engorda.
- **Inconsistência:** se um produto muda de categoria, é preciso corrigir milhares de linhas.
- **Lentidão:** o Power BI é mais rápido com tabelas estreitas e relacionamentos do que com uma tabela larga.

A solução é separar a informação em dois tipos de tabela.

|  | **Tabela fato** | **Tabela dimensão** |
| --- | --- | --- |
| O que guarda | Eventos e números: vendas, pedidos, horas trabalhadas | Descrições: produtos, clientes, lojas, datas |
| Tamanho | Muitas linhas (milhares a milhões) | Poucas linhas |
| Colunas típicas | Chaves + valores numéricos | Chave única + atributos de texto |
| Pergunta que responde | "Quanto?" "Quantos?" | "De quê?" "De quem?" "Quando?" "Onde?" |
| Prefixo sugerido | **f** (fVendas) | **d** (dProdutos) |

O desenho com a fato no centro e as dimensões ao redor se chama **esquema estrela**, e é o padrão recomendado pela Microsoft para o Power BI.

### 4.2 Relacionamentos

Um relacionamento liga duas tabelas por uma **coluna em comum**. Para ver e editar, vá à exibição **Modelo** (ícone do meio na barra lateral). Para criar, arraste a coluna de uma tabela sobre a coluna correspondente da outra, ou use **Gerenciar relacionamentos**.

Cada relacionamento tem três propriedades que precisam ser entendidas:

**1. Cardinalidade**, ou "quantos de cada lado":

| Tipo | Significado | Quando |
| --- | --- | --- |
| **Um para muitos (1:\*)** | Um produto aparece em muitas vendas | O caso normal: dimensão para fato |
| Muitos para muitos (*:*) | Os dois lados repetem a chave | Evite. Quase sempre sinal de modelagem errada |
| Um para um (1:1) | Cada linha casa com uma só | Raro; geralmente dá para fundir as tabelas |

**2. Direção do filtro:** de que lado para que lado o filtro "escorre". No caso normal, o filtro **flui da dimensão (lado 1) para a fato (lado muitos)**. Quando a aluna filtra Categoria = "Notebooks", a tabela dProdutos fica só com notebooks, e isso filtra fVendas.

Explique isso com um desenho no papel: setas saindo das dimensões e entrando na fato. **A seta nunca sai da fato para uma dimensão** no modelo padrão.

**3. Ativo ou inativo:** entre duas tabelas só pode haver **um** relacionamento ativo (linha contínua). Os outros ficam inativos (linha pontilhada) e só funcionam se uma medida os chamar explicitamente. Um caso clássico é a tabela de vendas ter data do pedido e data da entrega; o Módulo 6 mostra como usar o inativo.

**Regras de ouro dos relacionamentos:**

- Use **direção única**. Filtro bidirecional deve ser exceção consciente: ele cria ambiguidade e deixa o modelo lento.
- A chave do lado 1 precisa ser **única e sem vazios**. Se houver duplicata, o Power BI recusa a cardinalidade 1:\* ou cria *:* sem avisar claramente.
- Prefira chaves **numéricas** (IdProduto) a chaves de texto. São mais leves.
- Evite **caminhos duplos** entre duas tabelas (A chega a B por dois lados). O Power BI desativa um deles; isso gera surpresas.
- Colunas de relacionamento devem ter o **mesmo tipo de dado** nos dois lados.

### 4.3 Modelo-alvo do curso

A base de prática deve ficar assim. Peça que a aluna monte a lista abaixo **antes** de arrastar qualquer coisa, e só depois confira com o resultado na tela.

| De (lado muitos) | Para (lado 1) | Observação |
| --- | --- | --- |
| fVendas\[IdProduto\] | dProdutos\[IdProduto\] |  |
| fVendas\[IdCliente\] | dClientes\[IdCliente\] |  |
| fVendas\[IdLoja\] | dLojas\[IdLoja\] |  |
| fVendas\[IdVendedor\] | dVendedores\[IdVendedor\] |  |
| fVendas\[Data\] | dCalendario\[Data\] | Tabela criada em 4.4 |
| fMetas\[IdLoja\] | dLojas\[IdLoja\] | Metas compartilham a dimensão Loja |
| fMetas\[Mes\] | dCalendario\[Data\] | Meta lançada no dia 1 de cada mês |

**Não** crie um relacionamento entre dVendedores\[IdLoja\] e dLojas\[IdLoja\]. Ele criaria um segundo caminho entre Loja e Vendas (um direto, outro passando por Vendedor), e o Power BI deixaria um deles inativo. Aproveite para mostrar à aluna a mensagem de aviso se ela tentar: é um erro que ela vai encontrar no mundo real.

### 4.4 Tabela calendário: a dimensão mais importante

Todo relatório gerencial responde perguntas no tempo: mês contra mês, ano contra ano, acumulado do ano. Para isso o Power BI precisa de uma tabela de datas **contínua e completa**, sem buracos, com uma linha por dia, mesmo nos dias sem venda. A coluna de data da fato, sozinha, não serve: ela só tem os dias em que houve venda.

**Passo a passo:**

1. Na exibição **Relatório** ou **Tabela**, clique em **Modelagem > Nova tabela**.
2. Cole a fórmula abaixo e confirme com Enter:

```
dCalendario =
VAR _Inicio = DATE(YEAR(MIN(fVendas[Data])), 1, 1)
VAR _Fim = DATE(YEAR(MAX(fVendas[Data])), 12, 31)
RETURN
SELECTCOLUMNS(
    CALENDAR(_Inicio, _Fim),
    "Data", [Date],
    "Ano", YEAR([Date]),
    "Trimestre", "T" & QUARTER([Date]),
    "MesNum", MONTH([Date]),
    "Mes", FORMAT([Date], "mmm", "pt-BR"),
    "AnoMes", FORMAT([Date], "yyyy-MM"),
    "DiaSemanaNum", WEEKDAY([Date], 2),
    "DiaSemana", FORMAT([Date], "ddd", "pt-BR")
)
```

As duas variáveis (`VAR`) fazem o calendário começar em 1º de janeiro do primeiro ano com vendas e terminar em 31 de dezembro do último. **Anos completos** são obrigatórios para a inteligência de tempo do Módulo 6.

3. **Marque como tabela de datas:** selecione dCalendario, e em **Ferramentas de tabela** clique em **Marcar como tabela de datas**, escolhendo a coluna Data. Isso avisa o Power BI de que ela é a referência de tempo oficial.
4. **Ordene o mês pelo número:** por padrão, "abr" vem antes de "jan" porque o Power BI ordena texto em ordem alfabética. Selecione a coluna **Mes**, vá em **Ferramentas de coluna > Classificar por coluna** e escolha **MesNum**. Repita para DiaSemana, ordenando por DiaSemanaNum.
5. Crie o relacionamento **dCalendario\[Data\] → fVendas\[Data\]** e **dCalendario\[Data\] → fMetas\[Mes\]**.
6. **Oculte** a coluna de data bruta da fato (fVendas\[Data\]), para que ninguém use ela nos visuais por engano. A aluna sempre usará a data da dCalendario.

### 4.5 Deixando o modelo amigável

Um modelo bem arrumado é o que faz um colega usar o relatório sem pedir ajuda. Faça estes ajustes em cada tabela:

- **Ocultar** colunas técnicas: chaves (IdProduto, IdLoja...), colunas auxiliares. Clique com o direito na coluna > **Ocultar na exibição de relatório**. Colunas ocultas continuam funcionando em relacionamentos e fórmulas.
- **Não resumir** colunas numéricas que são identificadores. Selecione IdProduto, e em **Ferramentas de coluna > Resumo padrão** escolha **Não resumir**. Sem isso, o Power BI soma os códigos de produto num cartão.
- **Formatar** cada coluna: moeda como R$, percentual com %, datas como dd/mm/aaaa.
- **Categoria de dados:** marque Cidade, Estado e País como localização geográfica para que os mapas funcionem sem erro.
- **Hierarquias:** em dProdutos, crie Categoria > Subcategoria > Produto (clique com o direito em Categoria > Criar hierarquia). Elas habilitam o *drill* do Módulo 9.
- **Nomes claros**, sem prefixos técnicos, em português e sem abreviações obscuras.

### 4.6 Granularidades diferentes: o caso das metas

As vendas são diárias e por produto, mas as metas são **mensais e por loja**. Se a aluna tentar relacionar fMetas com dProdutos, não terá de onde ligar. A lição é: **tabelas com níveis de detalhe diferentes se encontram nas dimensões que ambas compartilham**, aqui Loja e Calendário. Por isso, um visual que mostre Meta e Venda lado a lado deve usar **Loja** ou **Mês** como eixo. Se usar Produto, a meta ficará repetida ou vazia, e isso é correto: não existe meta por produto.

### Exercício do Módulo 4

1. Importe as seis abas (ou continue o arquivo do Módulo 2).
2. Crie dCalendario com a fórmula acima, marque como tabela de datas e ordene Mês e DiaSemana.
3. Crie os sete relacionamentos da tabela 4.3 e confira que todos são 1:\* com direção única.
4. Faça os ajustes de 4.5: oculte chaves, desligue o resumo de IDs, formate colunas e crie a hierarquia de produtos.
5. Teste: coloque Ano (de dCalendario) e Quantidade (de fVendas) numa tabela. A soma deve bater com o total do cartão. Depois coloque Região (de dLojas) e confira novamente.
6. Salve como `Modulo04_Modelo.pbix`.

### Checklist de domínio

- [ ] Diferencio fato de dimensão com exemplos do próprio modelo.
- [ ] Explico por que o filtro flui da dimensão para a fato.
- [ ] Sei por que evitar muitos para muitos e filtro bidirecional.
- [ ] Criei e marquei uma tabela calendário, com mês ordenado corretamente.
- [ ] Ocultei as chaves e desliguei o resumo automático dos IDs.

### Erros comuns

- **"Os totais ficaram iguais em todas as linhas"**: falta relacionamento (ou ele está inativo) entre a dimensão usada e a fato.
- **Meses fora de ordem (abr, ago, dez, fev...)**: faltou classificar por coluna.
- **Calendário com anos incompletos:** o acumulado do ano e a comparação com o ano anterior ficam errados no primeiro e no último ano.
- **Relacionar pela coluna de texto de nome ("Produto") em vez do ID:** um nome repetido ou digitado diferente quebra o relacionamento.

## Módulo 5 — DAX: fundamentos

Ao fim deste módulo, a aluna escreve medidas, entende por que o mesmo cálculo dá resultados diferentes em cada célula do relatório e domina a função CALCULATE. Este é o módulo mais difícil do curso e merece o dobro do tempo. A dúvida central dela será "por que o número mudou?", e a resposta está sempre no **contexto**.

### 5.1 O que é DAX

**DAX** (*Data Analysis Expressions*) é a linguagem de fórmulas do Power BI. Se ela conhece Excel, a primeira impressão será familiar: nomes de função, parênteses, argumentos. A diferença está no que a fórmula enxerga. No Excel, uma fórmula aponta para **células** (B2:B100). No DAX, aponta para **colunas e tabelas inteiras**, e o resultado depende de **onde** a fórmula é avaliada.

Regras de sintaxe:

- Coluna: `Tabela[Coluna]`, por exemplo `fVendas[Quantidade]`. Sempre escreva a tabela antes da coluna.
- Medida: apenas `[Medida]`, sem tabela na frente. Isso permite distinguir de longe uma medida de uma coluna.
- Texto vai entre aspas duplas. Comentários começam com `//`.
- O DAX **não diferencia** maiúsculas de minúsculas nas funções (`sum` e `SUM` valem igual), mas escreva sempre em maiúsculas por convenção.

### 5.2 Coluna calculada ou medida?

Esta é a primeira decisão em qualquer cálculo, e a que mais gera confusão.

|  | **Coluna calculada** | **Medida** |
| --- | --- | --- |
| Quando calcula | Uma vez, na atualização dos dados | Na hora, a cada clique no relatório |
| Resultado | Um valor por linha da tabela | Um único valor, que muda conforme os filtros |
| Onde fica | Dentro da tabela, como qualquer coluna | No painel Dados, com ícone de calculadora |
| Memória | Ocupa espaço | Quase não ocupa |
| Serve para | Criar um atributo para filtrar, agrupar ou colocar no eixo | Somar, média, razão, % e qualquer número de resultado |

**Regra para decorar:** se o resultado vai para o **eixo, legenda ou filtro**, é coluna. Se vai para **valores**, é medida. Quando estiver em dúvida, escolha a medida.

### 5.3 Sua primeira medida

1. Na exibição Relatório, clique em **Modelagem > Nova medida** (ou clique com o direito na tabela fVendas).
2. Digite o nome, o sinal de igual e a fórmula:

```
Quantidade Vendida = SUM(fVendas[Quantidade])
```

3. Enter. A medida aparece no painel Dados. Arraste-a para um cartão.

**Organize as medidas:** crie uma tabela vazia só para elas (**Início > Inserir dados**, dê o nome `_Medidas`, carregue) e mova todas as medidas para lá pela guia **Ferramentas de medida > Tabela inicial**. Depois oculte a coluna vazia que veio junto. O sublinhado no começo do nome faz a tabela ficar no topo da lista.

### 5.4 Funções de agregação

| Função | O que faz | Exemplo |
| --- | --- | --- |
| `SUM` | Soma uma coluna | `SUM(fVendas[Quantidade])` |
| `AVERAGE` | Média de uma coluna | `AVERAGE(fVendas[Desconto])` |
| `MIN` / `MAX` | Menor e maior valor | `MAX(fVendas[Data])` |
| `COUNT` | Conta valores numéricos | `COUNT(fVendas[Quantidade])` |
| `COUNTROWS` | **Conta linhas** de uma tabela | `COUNTROWS(fVendas)` |
| `DISTINCTCOUNT` | Conta valores únicos | `DISTINCTCOUNT(fVendas[IdCliente])` |

É bom ela criar já três: `Número de Vendas = COUNTROWS(fVendas)`, `Clientes Ativos = DISTINCTCOUNT(fVendas[IdCliente])` e `Quantidade Vendida`.

### 5.5 Contexto de filtro: o conceito mais importante do DAX

Peça que ela coloque a medida `Quantidade Vendida` em um cartão e depois em uma tabela com **Categoria** na linha. O cartão mostra um número só. A tabela mostra um número para cada categoria e um total. É a **mesma** medida, escrita uma vez. O que mudou?

Resposta: o **contexto de filtro**. Antes de calcular cada célula, o Power BI aplica sobre o modelo todos os filtros que se aplicam àquele ponto. Esses filtros vêm de:

- **Linhas e colunas** do visual (a categoria daquela linha);
- **Segmentações de dados** na página;
- **Painel Filtros** (do visual, da página e do relatório);
- **Cliques** em outros visuais (filtro cruzado).

Depois dos filtros aplicados, a fórmula roda sobre o que sobrou. Ilustração com valores inventados:

| Célula do visual | Filtro naquele ponto | O que o SUM vê |
| --- | --- | --- |
| Cartão (sem filtro) | Nenhum | Todas as linhas de fVendas |
| Linha "Notebooks" | Categoria = Notebooks | Só vendas de notebooks |
| Linha "Notebooks" com segmentação em 2025 | Categoria = Notebooks e Ano = 2025 | Vendas de notebooks em 2025 |
| Linha de Total | Nenhum da linha (só segmentações) | Todas as linhas que sobraram |

Exercício mental poderoso: antes de cada clique, peça a ela que **prediga** o número ou o filtro que cada célula terá. Quando ela souber prever, entendeu.

### 5.6 Contexto de linha

O segundo contexto aparece quando o DAX percorre uma tabela **linha por linha**. Acontece em dois lugares: nas **colunas calculadas** e nas **funções iteradoras**, aquelas que terminam em X (`SUMX`, `AVERAGEX`, `MAXX`...).

Exemplo de coluna calculada na tabela fVendas (cada linha é avaliada sozinha):

```
Receita Linha = fVendas[Quantidade] * fVendas[PrecoUnitario] * (1 - fVendas[Desconto])
```

E a mesma ideia, mas como medida, com um iterador:

```
Receita = SUMX(
    fVendas,
    fVendas[Quantidade] * fVendas[PrecoUnitario] * (1 - fVendas[Desconto])
)
```

O `SUMX` faz o seguinte: para cada linha de fVendas, calcula a expressão, e depois soma tudo. Isso evita criar a coluna extra, poupa memória e continua respondendo aos filtros. **Prefira o SUMX à coluna calculada** neste caso.

Atenção: o contexto de linha **não filtra outras tabelas sozinho**. Para buscar na coluna de outra tabela, dentro de uma coluna calculada, use `RELATED`:

```
Categoria da Venda = RELATED(dProdutos[Categoria])
```

`RELATED` só funciona na direção fato para dimensão (lado muitos para lado 1), seguindo o relacionamento.

### 5.7 CALCULATE: a função central

`CALCULATE` calcula uma expressão **depois de modificar o contexto de filtro**. É a função mais importante do DAX.

```
CALCULATE( <expressão>, <filtro 1>, <filtro 2>, ... )
```

Exemplos:

```
Receita Online =
CALCULATE(
    [Receita],
    dLojas[Tipo] = "Online"
)

Receita 2025 =
CALCULATE(
    [Receita],
    dCalendario[Ano] = 2025
)

Receita Notebooks Sul =
CALCULATE(
    [Receita],
    dProdutos[Categoria] = "Notebooks",
    dLojas[Regiao] = "Sul"
)
```

Como ela pensa, passo a passo:

1. Pega o contexto de filtro **atual** da célula.
2. Aplica os filtros listados, **substituindo** qualquer filtro que já existisse sobre a mesma coluna.
3. Calcula a expressão dentro desse contexto novo.

O ponto 2 é a pegadinha clássica. Se um gráfico mostra Ano no eixo e a medida usa `CALCULATE(..., dCalendario[Ano] = 2025)`, todas as barras mostrarão o valor de 2025, porque o filtro do CALCULATE sobrescreve o filtro do eixo. Isso nem sempre é o desejado, e vira ferramenta quando ela entende.

Vários filtros, separados por vírgula, funcionam como **E**. Para **OU** sobre a mesma coluna, use `IN` ou `||`:

```
Receita Sul e Sudeste =
CALCULATE(
    [Receita],
    dLojas[Regiao] IN { "Sul", "Sudeste" }
)
```

### 5.8 DIVIDE: nunca use a barra

A divisão por zero gera erro ou infinito. A função `DIVIDE` resolve em silêncio e devolve vazio:

```
Custo Total = SUMX(fVendas, fVendas[Quantidade] * fVendas[CustoUnitario])
Lucro Bruto = [Receita] - [Custo Total]
Margem Bruta % = DIVIDE([Lucro Bruto], [Receita])
```

Acrescente um terceiro argumento se quiser outro resultado no lugar do vazio: `DIVIDE([Lucro Bruto], [Receita], 0)`. Note também como uma medida **reaproveita outras medidas**. Escreva cada ideia uma vez e referencie depois.

### 5.9 Removendo filtros: ALL e REMOVEFILTERS

O único jeito de calcular **"percentual do total"** é fazer o denominador ignorar os filtros do contexto. A função para isso é `REMOVEFILTERS` (dentro do CALCULATE):

```
Receita Total Geral =
CALCULATE([Receita], REMOVEFILTERS(dProdutos))

% do Total = DIVIDE([Receita], [Receita Total Geral])
```

`REMOVEFILTERS(dProdutos)` ignora qualquer filtro sobre a tabela dProdutos. Em uma tabela com Categoria nas linhas, o numerador é de cada categoria e o denominador é sempre o total. Para ignorar **todos** os filtros de todas as tabelas, use `REMOVEFILTERS()` sem argumento, mas lembre que isso também desfaz as segmentações da página.

O velho `ALL` faz o mesmo e continua muito comum em materiais antigos. A versão `REMOVEFILTERS` apenas deixa a intenção mais clara.

### 5.10 Funções lógicas

| Função | Uso | Exemplo |
| --- | --- | --- |
| `IF` | Se... então... senão | `IF([Margem Bruta %] > 0.3, "Boa", "Baixa")` |
| `SWITCH` | Vários casos, no lugar de IFs aninhados | `SWITCH(TRUE(), [Margem Bruta %] > 0.4, "A", [Margem Bruta %] > 0.2, "B", "C")` |
| `AND` / `&&`, `OR` / `\|\|` | Combinar condições | `[Receita] > 0 && [Clientes Ativos] > 10` |
| `ISBLANK` | Testa vazio | `IF(ISBLANK([Receita]), 0, [Receita])` |
| `SELECTEDVALUE` | Valor único escolhido no filtro | `SELECTEDVALUE(dCalendario[Ano], "Vários")` |

O `SWITCH(TRUE(), ...)` é um padrão muito usado para fazer faixas, porque avalia as condições em ordem e para na primeira verdadeira.

### 5.11 Formatação e documentação das medidas

- Selecione a medida e use **Ferramentas de medida > Formato** para escolher moeda, percentual ou número. Formate **na medida**, não no visual, assim vale em todo o relatório.
- Use a **descrição** da medida (painel Propriedades) para dizer em uma frase o que ela calcula. O texto aparece ao passar o mouse sobre o campo.
- Agrupe medidas em **pastas de exibição** (Receita, Custos, Clientes) no campo *Exibir pasta*.
- Para formatar o código de medidas longas, use o site **DAX Formatter** (daxformatter.com), que organiza a fórmula em linhas e recuos.

### Exercício do Módulo 5

No arquivo `Modulo04_Modelo.pbix`, crie, **nesta ordem**, as medidas abaixo na tabela `_Medidas`. Para cada uma, ela deve dizer em voz alta o que espera ver antes de colocar no visual.

| # | Medida | Dica |
| --- | --- | --- |
| 1 | Quantidade Vendida | `SUM` |
| 2 | Número de Vendas | `COUNTROWS` |
| 3 | Receita | `SUMX` com quantidade, preço e desconto |
| 4 | Custo Total | `SUMX` |
| 5 | Lucro Bruto | Receita menos Custo |
| 6 | Margem Bruta % | `DIVIDE` |
| 7 | Ticket Médio | `DIVIDE` da Receita pelo Número de Vendas |
| 8 | Clientes Ativos | `DISTINCTCOUNT` |
| 9 | Receita Online | `CALCULATE` com o tipo da loja |
| 10 | % do Total | `DIVIDE` com `REMOVEFILTERS` |
| 11 | Meta de Vendas | `SUM(fMetas[MetaVendas])` |
| 12 | Atingimento da Meta % | `DIVIDE` de Receita por Meta |

Teste cada medida em uma tabela com Categoria, depois com Região, depois com Ano. Para as medidas 11 e 12, teste **apenas** com Loja ou Mês nas linhas, pelo que foi visto em 4.6. Salve como `Modulo05_DAX.pbix`.

### Checklist de domínio

- [ ] Explico a diferença entre coluna calculada e medida e escolho a certa.
- [ ] Descrevo o contexto de filtro de qualquer célula do relatório.
- [ ] Sei por que o SUMX percorre linha por linha.
- [ ] Explico, com minhas palavras, o que o CALCULATE faz.
- [ ] Calculo percentual do total com REMOVEFILTERS.
- [ ] Uso DIVIDE em vez da barra.

### Erros comuns

- **Criar coluna calculada onde cabia uma medida.** O arquivo cresce e o cálculo não responde bem aos filtros.
- **Somar percentuais ou médias.** Uma medida de razão (margem, ticket médio) **nunca** deve ser somada: calcule sempre numérico e denominador separados e divida no fim.
- **Esquecer que o CALCULATE sobrescreve filtros** do mesmo campo e estranhar que o gráfico por ano mostre o mesmo valor em todas as barras.
- **Usar `/` em vez de DIVIDE** e ver erro ou "infinito" nas linhas sem dados.
- **Escrever a medida sem testar em tabela simples primeiro.** Visuais bonitos escondem erros; uma tabela mostra tudo.

## Módulo 6 — DAX intermediário: tempo, iteração e ranking

Ao fim deste módulo, a aluna calcula comparações no tempo (acumulado do ano, ano anterior, variação %), rankings e participações, e escreve fórmulas longas de forma legível. São as medidas que todo diretor pede: "quanto crescemos em relação ao ano passado?", "quais são os 5 melhores produtos?".

### 6.1 Variáveis: VAR e RETURN

Variáveis guardam um resultado intermediário com nome. Elas trazem três ganhos: a fórmula fica mais fácil de ler, o cálculo não é repetido e fica simples de testar por partes.

```
Variação vs Meta % =
VAR _Receita = [Receita]
VAR _Meta = [Meta de Vendas]
RETURN
    DIVIDE(_Receita - _Meta, _Meta)
```

Regras: o nome começa com `_` por convenção; `VAR` declara; `RETURN` devolve o resultado final. Uma variável é calculada **uma vez**, no contexto em que foi declarada, e não muda mais. Para depurar, troque o `RETURN` por uma variável e veja o valor dela sozinho.

### 6.2 Inteligência de tempo

A inteligência de tempo é um grupo de funções que **mudam o filtro de datas** antes de calcular. Para a inteligência de tempo funcionar, precisa-se de três coisas, que a aluna criou no Módulo 4:

- uma tabela calendário **contínua**, sem datas faltando;
- ela **marcada como tabela de datas**;
- o relacionamento entre dCalendario\[Data\] e a coluna de data da fato.

Sempre use as funções sobre a coluna **dCalendario\[Data\]**, nunca sobre a data da fato.

| Medida | Fórmula | O que mostra |
| --- | --- | --- |
| Receita YTD | `TOTALYTD([Receita], dCalendario[Data])` | Acumulado do ano até a data do contexto |
| Receita Ano Anterior | `CALCULATE([Receita], SAMEPERIODLASTYEAR(dCalendario[Data]))` | O mesmo período, um ano antes |
| Receita Mês Anterior | `CALCULATE([Receita], DATEADD(dCalendario[Data], -1, MONTH))` | O mês imediatamente anterior |
| Receita Últimos 12 Meses | `CALCULATE([Receita], DATESINPERIOD(dCalendario[Data], MAX(dCalendario[Data]), -12, MONTH))` | Janela móvel de 12 meses |
| Variação Anual % | `DIVIDE([Receita] - [Receita Ano Anterior], [Receita Ano Anterior])` | Crescimento sobre o ano anterior |

Como funciona por dentro, para explicar: se o visual está em **março de 2025**, o filtro de datas é de 1 a 31/03/2025. O `SAMEPERIODLASTYEAR` desloca esse filtro para 1 a 31/03/2024, e o `CALCULATE` calcula a Receita naquele período novo. O gráfico continua mostrando março de 2025 no eixo; só o número vem do ano anterior.

Duas armadilhas que ela encontrará:

- **Primeiro ano sem comparação:** em 2024, a Receita Ano Anterior é vazia, porque não há 2023 nos dados. Isso está certo, e a variação % vai mostrar vazio graças ao DIVIDE.
- **Período incompleto:** se o ano atual tem dados só até outubro, o acumulado do ano anterior vai até dezembro e a comparação fica injusta. Em dados reais, delimite os dois lados até a mesma data.

A média móvel de três meses, útil para suavizar um gráfico de linhas:

```
Receita Média Móvel 3M =
DIVIDE(
    CALCULATE(
        [Receita],
        DATESINPERIOD(dCalendario[Data], MAX(dCalendario[Data]), -3, MONTH)
    ),
    3
)
```

Ela serve para visuais mensais. Nos dois primeiros meses da série, o valor fica subestimado, porque não existem três meses anteriores.

### 6.3 Iteradores e transição de contexto

No Módulo 5, ela viu o `SUMX` percorrendo fVendas. Os iteradores aceitam qualquer tabela, e o resultado depende de uma regra importante, chamada **transição de contexto**:

> Quando uma **medida** é chamada dentro de um contexto de linha, o DAX transforma a linha atual em um filtro, como se houvesse um CALCULATE escondido.

Exemplo prático, o ticket médio **por cliente**:

```
Receita Média por Cliente =
AVERAGEX(
    VALUES(dClientes[IdCliente]),
    [Receita]
)
```

O `AVERAGEX` percorre cada cliente visível no contexto. Para cada um, chama `[Receita]`, e a transição de contexto faz a medida calcular **só para aquele cliente**. No fim, faz a média desses valores.

Teste de entendimento: crie uma coluna calculada em dClientes chamada `Receita do Cliente = [Receita]`. Cada linha mostrará a receita daquele cliente, e não o total repetido. Se ela conseguir explicar por quê, dominou o conceito.

Outros iteradores úteis:

| Função | Pergunta que responde | Exemplo |
| --- | --- | --- |
| `MAXX` | Qual é o maior valor entre as linhas? | `MAXX(VALUES(dLojas[Loja]), [Receita])` mostra a receita da melhor loja |
| `MINX` | Qual é o menor? | `MINX(VALUES(dLojas[Loja]), [Receita])` |
| `COUNTX` | Quantas linhas têm valor? | `COUNTX(fVendas, fVendas[Desconto])` |
| `CONCATENATEX` | Junte textos de várias linhas | `CONCATENATEX(VALUES(dLojas[Regiao]), dLojas[Regiao], ", ")` |

### 6.4 Rankings e Top N

```
Ranking Produto =
IF(
    HASONEVALUE(dProdutos[Produto]),
    RANKX(ALL(dProdutos[Produto]), [Receita], , DESC, DENSE)
)
```

Leitura da fórmula:

- `HASONEVALUE` garante que o ranking só apareça em linhas de um produto, e não na linha de total, onde não faria sentido.
- `ALL(dProdutos[Produto])` define a lista de produtos que concorrem. Com ALL, o ranking considera **todos** os produtos, ignorando segmentações de categoria. Para ranquear só dentro do que está selecionado, troque por `ALLSELECTED`.
- `DESC` ordena do maior para o menor; `DENSE` não pula posições em caso de empate (1, 2, 2, 3).

Para somar só os cinco melhores, use `TOPN`:

```
Receita Top 5 Produtos =
CALCULATE(
    [Receita],
    TOPN(5, ALL(dProdutos[Produto]), [Receita])
)
```

Para a maioria dos relatórios, o **filtro Top N do painel de filtros** do visual resolve sem DAX (Módulo 7). Use a fórmula quando precisar do Top N dentro de outro cálculo, como "participação dos 5 maiores no total".

### 6.5 A família ALL: três jeitos de ignorar filtros

A confusão entre estas funções é uma das maiores fontes de erro. Resuma em uma tabela e faça a aluna testar cada uma em um visual com segmentação.

| Função | O que ignora | Quando usar |
| --- | --- | --- |
| `REMOVEFILTERS(tabela)` ou `ALL` | **Todos** os filtros daquela tabela ou coluna, inclusive segmentações | Total geral absoluto |
| `ALLSELECTED(tabela)` | Os filtros do **visual**, mas respeita os filtros externos (segmentações, página) | "Percentual do que está selecionado" |
| `ALLEXCEPT(tabela, coluna)` | Todos os filtros da tabela, **exceto** os da coluna indicada | Percentual dentro de um grupo (da categoria, da região) |

Exemplos:

```
% da Categoria =
DIVIDE(
    [Receita],
    CALCULATE([Receita], ALLEXCEPT(dProdutos, dProdutos[Categoria]))
)

% do Total Selecionado =
DIVIDE(
    [Receita],
    CALCULATE([Receita], ALLSELECTED(dProdutos))
)
```

O primeiro mostra, para cada produto, a participação dele dentro da **sua** categoria. O segundo mostra a participação dentro do conjunto que a aluna filtrou na tela, e por isso é o preferido em relatórios interativos.

### 6.6 FILTER, CALCULATETABLE e filtros com condição em medidas

O filtro simples do CALCULATE (`dLojas[Tipo] = "Online"`) não aceita **medidas** na condição. Quando a condição depende de um cálculo, use `FILTER`:

```
Receita de Clientes Grandes =
CALCULATE(
    [Receita],
    FILTER(VALUES(dClientes[IdCliente]), [Receita] > 10000)
)
```

O `FILTER` percorre a lista de clientes, e, graças à transição de contexto, a condição `[Receita] > 10000` é avaliada **por cliente**. O CALCULATE então soma a receita só dos clientes aprovados. `CALCULATETABLE` é o irmão do CALCULATE que devolve uma **tabela** em vez de um número.

### 6.7 Relacionamento inativo: USERELATIONSHIP

Imagine uma tabela de vendas com **duas** datas, pedido e entrega. Só uma pode ter o relacionamento ativo com o calendário (digamos, a do pedido). Para analisar pela outra, uma medida ativa o relacionamento inativo apenas durante aquele cálculo:

```
Receita por Data de Entrega =
CALCULATE(
    [Receita],
    USERELATIONSHIP(fVendas[DataEntrega], dCalendario[Data])
)
```

Observação: a base do curso não tem data de entrega. O exemplo é teórico; mostre a ideia e, se quiser praticar, peça que ela adicione uma coluna `DataEntrega` na fato.

### 6.8 Parâmetros de simulação (What-if)

Gestores adoram perguntar "e se". O recurso **Modelagem > Novo parâmetro > Intervalo numérico** cria, de uma vez, uma tabela com uma lista de valores, uma segmentação e uma medida que devolve o valor escolhido. Exemplo: um parâmetro chamado "Desconto Simulado", de 0% a 30%, passo de 1%.

```
Receita Simulada =
SUMX(
    fVendas,
    fVendas[Quantidade] * fVendas[PrecoUnitario] * (1 - [Valor Desconto Simulado])
)
```

O nome da medida do parâmetro (`Valor Desconto Simulado` acima) é criado pelo Power BI a partir do nome que ela der ao parâmetro. Confira o nome na lista de campos antes de escrever a fórmula. O gestor mexe na segmentação e vê o impacto na receita na hora.

### 6.9 Depurando fórmulas: a exibição de Consulta DAX

Quando uma medida não bate, não fique tentando "no escuro". Na exibição **Consulta DAX** (terceiro ícone da barra lateral), ela pode pedir uma tabela de resultado e ver todos os números de uma vez:

```
EVALUATE
SUMMARIZECOLUMNS(
    dProdutos[Categoria],
    "Receita", [Receita],
    "Custo", [Custo Total],
    "Margem", [Margem Bruta %]
)
ORDER BY dProdutos[Categoria]
```

O botão **Executar** mostra o resultado embaixo. Também há as **Consultas rápidas**: clique com o botão direito em uma medida ou tabela no painel Dados e escolha, por exemplo, **Avaliar** ou **Definir e avaliar**, e o Power BI escreve a consulta de teste para você. Use sempre que precisar comparar a medida com um número esperado.

### Exercício do Módulo 6

Crie as medidas abaixo, uma de cada vez, e teste todas em uma matriz com **Ano e Mês** nas linhas.

| # | Medida | Dica |
| --- | --- | --- |
| 1 | Receita YTD | `TOTALYTD` |
| 2 | Receita Ano Anterior | `SAMEPERIODLASTYEAR` |
| 3 | Variação Anual % | `DIVIDE` com variáveis |
| 4 | Receita Mês Anterior | `DATEADD` |
| 5 | Receita Últimos 12 Meses | `DATESINPERIOD` |
| 6 | Ranking Produto | `RANKX` com `HASONEVALUE` |
| 7 | % da Categoria | `ALLEXCEPT` |
| 8 | % do Total Selecionado | `ALLSELECTED` |
| 9 | Receita de Clientes Grandes | `FILTER` + `CALCULATE` |
| 10 | Receita Simulada | Parâmetro de simulação |

Desafio final: reescreva a Variação Anual % com **variáveis**, de modo que cada trecho tenha nome. Salve como `Modulo06_DAX_Intermediario.pbix`.

### Checklist de domínio

- [ ] Escrevo medidas com VAR e RETURN.
- [ ] Sei por que a tabela calendário precisa ser contínua e marcada como tabela de datas.
- [ ] Calculo YTD, ano anterior e variação percentual.
- [ ] Explico com minhas palavras a transição de contexto.
- [ ] Diferencio ALL, ALLSELECTED e ALLEXCEPT na prática.
- [ ] Uso a exibição de Consulta DAX para conferir números.

### Erros comuns

- **Inteligência de tempo devolvendo vazio ou o mesmo valor:** quase sempre é porque a função usou a coluna de data da fato, ou a tabela calendário não está marcada ou tem buracos.
- **Mostrar o ranking na linha de Total:** esquecer o `HASONEVALUE` faz o total mostrar "1".
- **Usar `ALL` quando queria `ALLSELECTED`** e ver o percentual "ignorar" a segmentação de ano.
- **Condição com medida dentro do filtro simples do CALCULATE:** o Power BI recusa. Use FILTER.
- **Fórmulas de 15 linhas sem variáveis:** ninguém consegue manter. Quebre em VARs.

## Módulo 7 — Visualizações, filtros e formatação

Ao fim deste módulo, a aluna escolhe o gráfico certo para cada pergunta, monta páginas com os principais visuais, usa segmentações e filtros e formata tudo com cuidado. Este é o módulo mais divertido, e por isso o mais perigoso: é fácil colocar visuais demais. A regra de ensino aqui é **começar pela pergunta, não pelo gráfico**.

### 7.1 Qual visual para qual pergunta

| A pergunta é... | Use | Evite |
| --- | --- | --- |
| Quanto é o número principal? | **Cartão** | Gráfico para um número só |
| Como se comparam categorias? | **Barras** (nomes longos) ou **colunas** (poucos itens) | Pizza com muitas fatias |
| Como evoluiu no tempo? | **Linhas** (tendência) ou **colunas** (períodos distintos) | Barras horizontais para tempo |
| Qual a participação de cada parte? | **Barras empilhadas 100%**, **rosca** (até 5 partes), **treemap** | Rosca com 12 fatias |
| Quem são os maiores e menores? | **Barras** ordenadas | Colunas sem ordem |
| Meta contra realizado? | **KPI**, **medidor**, **barras com linha de meta** | Dois cartões soltos |
| Como explicar uma variação no total? | **Cascata** | Tabela de diferenças |
| Duas medidas se relacionam? | **Dispersão** | Linhas com dois eixos Y |
| Onde acontece? | **Mapa** ou **mapa de preenchimento** | Mapa quando só há 3 estados |
| Preciso do detalhe exato? | **Tabela** ou **matriz** | Gráfico, se o leitor precisa do número |

**Ordem de escolha para ensinar:** primeiro, a pergunta; segundo, o tipo de dado (tempo, categoria, número); terceiro, o visual. Se o visual não ajuda a responder em 5 segundos, é o visual errado.

### 7.2 Anatomia de um visual

Ao clicar em um visual, o painel **Visualizações** mostra duas guias: **Construir visual** (campos) e **Formatar visual** (aparência). Cada tipo de visual tem áreas de campos, parecidas entre si:

- **Eixo X (ou Categoria):** o que vai nas colunas ou barras: mês, produto, região.
- **Eixo Y (ou Valores):** o número que define a altura, quase sempre uma **medida**.
- **Legenda:** divide as barras por cor, conforme uma segunda categoria.
- **Dicas de ferramenta:** campos extras que aparecem ao passar o mouse.

Ensine a ela uma regra simples: **colunas das dimensões vão nos eixos e na legenda; medidas vão nos valores.** Se ela tentar o contrário, o resultado quase sempre será estranho, e isso é uma boa pista de erro.

### 7.3 Os visuais principais, passo a passo

**Cartão.** Arraste uma medida para a tela e escolha o visual Cartão. Em **Formatar visual**, ajuste a unidade de exibição (automático, milhares, milhões) e as casas decimais. O Power BI tem um visual de **Cartão novo**, que aceita várias medidas no mesmo bloco, cada uma com rótulo e referência. Teste os dois.

**Colunas e barras.** Eixo X = campo categórico (dCalendario\[Mes\]), Valores = medida. Para ordenar, use os três pontinhos no canto do visual > **Classificar eixo** > escolher a coluna ou medida e a direção. Para ver o total de cada barra quando há legenda, use o gráfico empilhado e ligue os rótulos de dados.

**Linhas.** Mesma montagem, com o tempo no eixo X. Em **Formatar > Eixo X**, o tipo **Contínuo** espaça pontos por data real e o tipo **Categórico** coloca pontos igualmente espaçados. Para a maioria dos relatórios mensais, use categórico.

**Combinação (colunas e linha).** Colunas para um número (Receita) e linha para outro (Margem %), com eixos secundários. Use com cuidado: dois eixos Y confundem leitores. Se duas medidas têm escalas muito diferentes, a combinação é útil; se têm a mesma, prefira um único eixo.

**Matriz.** O "tabela dinâmica" do Power BI. Linhas = hierarquia (Categoria > Subcategoria), Colunas = Ano, Valores = medidas. Com **Formatar > Cabeçalhos de linha**, ela liga os botões de **expandir e recolher**. Perfeita para relatórios gerenciais que precisam de detalhe e total juntos.

**Tabela.** Lista simples de colunas e medidas. Use para detalhamento, e não como visual principal.

**Rosca e treemap.** Para participação. Se a aluna precisa explicar para a diretoria a diferença entre 31% e 34%, use barras, não rosca. Pessoas comparam comprimentos melhor que ângulos.

**Mapa.** Precisa que as colunas de localização tenham a **categoria de dados** certa (Cidade, Estado), como visto no Módulo 4. Para um mapa de estados do Brasil, o **mapa de preenchimento** (colorido por intensidade) costuma ser mais claro que bolhas.

**Cascata.** Mostra como se chega de um valor a outro, com incrementos e decrementos. Um uso clássico: receita menos descontos menos custos igual a lucro.

**KPI e medidor.** O KPI mostra valor, meta e uma tendência. Precisa de uma medida de **indicador**, uma de **meta** e um eixo de tendência (mês). O medidor mostra um valor contra uma meta, com mínimo e máximo; fica bom, mas ocupa muito espaço para pouca informação.

### 7.4 Segmentações de dados

Segmentações são filtros **visíveis**, que o leitor opera com o clique. Para criar, escolha o visual **Segmentação de Dados** e coloque um campo nele. O **estilo** muda em **Formatar > Configurações da segmentação > Opções**:

| Estilo | Melhor para |
| --- | --- |
| **Bloco** (botões) | Poucas opções: ano, região, tipo de loja |
| **Lista** | Opções médias, com busca |
| **Suspensa** (dropdown) | Muitas opções, em espaço pequeno |
| **Entre** (barra) | Intervalos de datas ou valores |
| **Data relativa** | "Últimos 30 dias", "este mês" |

Dicas:

- Para permitir mais de uma seleção sem segurar Ctrl, ative **Seleção múltipla com Ctrl/Shift** e mostre a opção "Selecionar tudo".
- **Sincronizar segmentações:** para a escolha valer em várias páginas, vá em **Exibir > Sincronizar segmentações** e marque as páginas.
- Use campos **da tabela calendário**, e não da fato, nas segmentações de tempo.
- Mais de quatro segmentações numa página polui. Escolha as que o gestor usa de fato.

### 7.5 O painel de filtros

O painel **Filtros** tem três níveis, que a aluna precisa distinguir:

| Nível | Afeta | Exemplo |
| --- | --- | --- |
| **Neste visual** | Só aquele visual | Mostrar só os 5 maiores produtos neste gráfico |
| **Nesta página** | Todos os visuais da página | Página só com a região Sul |
| **Em todas as páginas** | O relatório inteiro | Excluir lojas de teste de todo o relatório |

Tipos de filtro: **básico** (marcar valores), **avançado** (condições como "contém" ou "maior que"), **N principais** (os 5 maiores por uma medida) e **data relativa**.

**Segmentação ou filtro?** A diferença: a segmentação é para o **leitor** mexer; o filtro do painel é uma **regra fixa do autor**. Você pode ocultar ou bloquear filtros do painel para o leitor não alterar por engano.

### 7.6 Formatação de visuais

Em **Formatar visual**, há duas seções: **Visual** (o gráfico em si) e **Geral** (título, tamanho e posição, efeitos, cabeçalho, dicas). Ajustes que fazem diferença imediata:

- **Título** que diga o que o gráfico mostra, em frase curta: "Receita por mês", e não "Gráfico1".
- **Rótulos de dados** ligados, e o **eixo Y** desligado quando há rótulos. Menos tinta, mesma informação.
- **Linhas de grade** discretas ou desligadas.
- **Unidades de exibição** em mil ou milhões, para não ter números enormes.
- **Cores:** coerentes entre os visuais (Módulo 8).
- **Fonte** com tamanho mínimo de 10 a 12 pt e contraste forte.
- **Alinhamento e espaçamento:** use **Formatar > Alinhar** e **Distribuir** com os visuais selecionados.

### 7.7 Formatação condicional

Colore células, barras ou fontes conforme um valor. Para ativar, clique no campo no painel Valores da tabela ou matriz > **Formatação condicional**. Três modos principais:

- **Escala de cores:** do vermelho ao verde, conforme o valor (mínimo, máximo). Ótimo para calor em matrizes.
- **Regras:** "se maior ou igual a 100%, verde; se menor que 80%, vermelho". Controle exato.
- **Valor do campo:** a cor vem de uma **medida** que devolve um código hexadecimal. É o modo mais poderoso e reutilizável.

```
Cor Atingimento =
SWITCH(
    TRUE(),
    [Atingimento da Meta %] >= 1, "#2E7D32",
    [Atingimento da Meta %] >= 0.8, "#F9A825",
    "#C62828"
)
```

Ela escolhe **Valor do campo** e aponta para a medida `Cor Atingimento`. Mudando as regras uma vez na medida, todos os visuais que a usam mudam juntos.

Também existem **barras de dados** (mini gráfico dentro da célula) e **ícones** (setas e semáforos). À cor, sempre junte um **segundo sinal** (seta, ícone ou texto), porque cerca de 1 em cada 12 homens tem alguma dificuldade com vermelho e verde.

### 7.8 Interação entre visuais

Por padrão, clicar em um elemento de um visual **filtra os outros** da página (filtro cruzado) ou os **destaca** (os outros ficam mais claros, mas mostram o total). Para controlar, selecione o visual que será clicado, vá em **Formato > Editar interações**, e em cada outro visual escolha: filtrar, destacar ou nenhum. Casos típicos de desligar: cartões de totais que não devem mudar e gráficos de tendência que sempre devem mostrar tudo.

### Exercício do Módulo 7

No arquivo `Modulo06_DAX_Intermediario.pbix`, monte duas páginas:

**Página 1: Visão Geral**

1. Quatro cartões no topo: Receita, Lucro Bruto, Margem Bruta % e Ticket Médio.
2. Gráfico de colunas: Receita por mês, com a linha da Receita Ano Anterior (combinação).
3. Barras: Receita por categoria, ordenadas do maior para o menor.
4. Barras: Top 5 produtos por Receita (filtro N principais).
5. Mapa de preenchimento ou barras: Receita por estado.
6. Rosca: Receita por segmento de cliente.
7. Segmentações: Ano (bloco) e Região (lista).

**Página 2: Lojas e Metas**

1. Matriz com Loja nas linhas e as colunas Receita, Meta, Atingimento da Meta % e Variação Anual %.
2. Formatação condicional de **valor do campo** em Atingimento, usando a medida `Cor Atingimento`, e um ícone de seta em Variação Anual %.
3. Uma segmentação de Ano **sincronizada** com a página 1.

Regra de ouro: nesta etapa ainda **não** se preocupe em deixar bonito. O Módulo 8 trata de design. Salve como `Modulo07_Visuais.pbix`.

### Checklist de domínio

- [ ] Escolho o visual a partir da pergunta, não do gosto.
- [ ] Sei separar os campos de dimensão e de medida em cada visual.
- [ ] Diferencio segmentação de filtro do painel e os três níveis do painel.
- [ ] Sincronizei uma segmentação entre páginas.
- [ ] Aplico formatação condicional por valor do campo.
- [ ] Edito as interações para que cartões-chave não sejam filtrados quando não devem.

### Erros comuns

- **Gráfico com mais de sete a oito categorias de cor:** ninguém distingue. Agrupe ou use barras.
- **Eixo Y que não começa em zero** em gráfico de colunas, exagerando diferenças pequenas.
- **Rosca ou pizza com muitas fatias.**
- **Esquecer de ordenar** barras do maior para o menor.
- **Segmentação usando data da tabela fato** e quebrando a inteligência de tempo.
- **Culpar a medida sem olhar os filtros.** Quando um número parece errado, abra primeiro o painel de filtros: um filtro de página esquecido explica a maioria dos casos.

## Módulo 8 — Design e storytelling para dashboards gerenciais

Ao fim deste módulo, a aluna transforma uma página cheia de gráficos em um painel que o gestor entende em poucos segundos e usa para decidir. A diferença entre um relatório amador e um profissional raramente está na técnica: está na clareza. Este módulo ensina a pensar antes de construir.

### 8.1 Comece pelo briefing, não pelo Power BI

Antes de abrir o programa, ela responde às cinco perguntas abaixo, por escrito, em meia página. Se não conseguir responder, o dashboard ainda não deve ser construído.

| Pergunta | Exemplo de resposta |
| --- | --- |
| **Quem** vai usar? | Diretora comercial e quatro gerentes regionais |
| **Que decisão** isso apoia? | Onde reforçar equipe e estoque no próximo trimestre |
| **Com que frequência** é consultado? | Toda segunda-feira, em reunião de 20 minutos |
| **Em que dispositivo?** | Notebook na reunião e celular durante a semana |
| **Quais são os 5 a 7 números** que importam? | Receita, margem, atingimento da meta, ticket médio, clientes ativos |

Três tipos de dashboard pedem soluções diferentes:

| Tipo | Foco | Características |
| --- | --- | --- |
| **Estratégico** | Resultado e metas, para diretoria | Poucos KPIs, tendência, comparação com meta, quase sem filtros |
| **Analítico** | Investigar causas | Muitos filtros, matrizes, drill, comparativos |
| **Operacional** | Acompanhar o dia a dia | Atualização frequente, listas, alertas, exceções |

A maior pegadinha de quem começa é misturar os três numa mesma página. Separe em páginas diferentes.

### 8.2 A pirâmide da leitura: resumo, tendência, detalhe

Um bom painel gerencial conta a história em três níveis, de cima para baixo e da esquerda para a direita, que é como as pessoas leem:

1. **Resumo (topo):** os KPIs principais, em cartões grandes, cada um com seu comparativo.
2. **Tendência e comparação (meio):** como evoluiu no tempo e como se compara com a meta ou com o ano anterior.
3. **Detalhe (base):** onde estão os problemas: ranking, matriz, tabela.

O leitor pode parar em qualquer nível e já ter saído com algo útil. Quem quer investigar desce.

Teste dos 5 segundos: mostre a página a alguém por 5 segundos, esconda e pergunte "o que você viu?". Se a pessoa não lembrar do essencial ("as vendas caíram", "a região Sul está abaixo da meta"), a página está confusa.

### 8.3 Layout e grade

- **Tamanho da página:** use o padrão **16:9** (1280 × 720 pixels), que cabe em telas de reunião e projetores. Em **Formatar página > Configurações da página de tela**, confirme o tipo.
- **Grade invisível:** pense em uma malha de 12 colunas e margens iguais, de uns 20 pixels. Alinhe tudo à grade. Use **Formato > Alinhar** e **Distribuir** para não depender do olho.
- **Espaço em branco** é parte do design. Ele separa grupos e descansa a vista. Painel apertado cansa.
- **Mesma posição em todas as páginas:** título, filtros e logo sempre no mesmo lugar. Quem navega de página em página não precisa reaprender.

Um esqueleto de página gerencial que serve para a maioria dos casos:

&#91;embedded content: esqueleto de página gerencial · 3 níveis\]

Os KPIs no topo à esquerda recebem o primeiro olhar, e a matriz de detalhe fica por último, para quem quer investigar.

### 8.4 Cores com intenção

Cor é o recurso mais mal usado em dashboards. Regras para a aluna seguir:

- **Uma cor principal** da marca ou do tema, usada para o dado principal.
- **Cinzas** para tudo que é secundário (comparações, ano anterior, rótulos).
- **Cor de alerta** (vermelho ou laranja) **só quando algo exige atenção**. Se tudo está colorido, nada se destaca.
- **Verde e vermelho** apenas para bom e ruim, e sempre acompanhados de seta, ícone ou texto.
- **Contraste:** texto escuro sobre fundo claro (ou o contrário), nunca cinza claro sobre branco.
- Não use mais de **5 a 6 cores** de série. Além disso, agrupe categorias em "Outros".

**Tema de cores reaproveitável.** Para não escolher cor visual a visual, ela cria um tema uma vez e aplica ao relatório todo. Em **Exibir > Temas > Personalizar o tema atual**, define as cores. Também pode salvar um arquivo `.json` e importar em outros relatórios. Um exemplo mínimo, que ela pode colar em um arquivo de texto com a extensão .json e importar em **Exibir > Temas > Procurar temas**:

```
{
  "name": "Tema Gerencial",
  "dataColors": ["#1F4E79", "#2E86C1", "#85C1E9", "#F5B041", "#C0392B", "#7F8C8D"],
  "background": "#FFFFFF",
  "foreground": "#1F2933",
  "tableAccent": "#1F4E79"
}
```

Se quiser o tema com a identidade da empresa dela, peça o logotipo e use um seletor de cores (conta-gotas) para pegar os tons exatos.

### 8.5 Tipografia

- **Uma família de fonte** só (o padrão Segoe UI é excelente). Misturar fontes denuncia amadorismo.
- Três tamanhos bastam: **título da página** (20 a 24), **valor dos KPIs** (28 a 36), **rótulos e legendas** (10 a 12).
- Negrito só para o que realmente importa.
- Textos curtos e em português claro. Em vez de "Rcta. Liq. YoY", escreva "Receita líquida vs. ano anterior".

### 8.6 Cartões de KPI que informam

Um número sozinho não diz se está bom ou ruim: "R$ 4,2 milhões" não significa nada sem referência. Cada cartão deve ter três elementos:

1. **O valor**, grande.
2. **O rótulo**, pequeno e claro.
3. **A comparação**, em seta e cor: contra o ano anterior, contra a meta ou contra o mês anterior.

Uma medida de texto monta a comparação:

```
Texto Variação Anual =
VAR _v = [Variação Anual %]
RETURN
    IF(
        ISBLANK(_v),
        "sem comparação",
        IF(_v >= 0, "▲ ", "▼ ") & FORMAT(ABS(_v), "0.0%") & " vs. ano anterior"
    )
```

Com o **Cartão novo**, ela coloca essa medida como rótulo de referência abaixo do valor e usa a medida de cor (como a `Cor Atingimento`, do Módulo 7) para pintar a seta.

### 8.7 Storytelling: cada página conta uma coisa

- **Títulos que concluem.** Em vez de "Receita por região", "Região Sul está 12% abaixo da meta". O título diz o que olhar. O Módulo 9 mostra como fazer títulos dinâmicos, que se atualizam sozinhos.
- **Um gráfico, uma mensagem.** Se ela não consegue dizer em uma frase o que o gráfico mostra, ele tem coisa demais.
- **Destaque só o que importa.** Em um gráfico de barras, deixe tudo cinza e pinte de cor principal apenas a barra que conta a história.
- **Remova a poluição:** bordas, sombras, linhas de grade pesadas, legendas repetidas, eixos desnecessários. Pergunte para cada elemento: "se eu tirar, alguém sente falta?"
- **Ordem lógica:** do geral ao específico, do problema à causa.

### 8.8 Estrutura do relatório e navegação

Um relatório gerencial completo costuma ter este roteiro:

| Página | Função |
| --- | --- |
| **Capa ou Resumo executivo** | KPIs principais e semáforos; é a página que a diretoria vê |
| **Páginas temáticas** | Vendas, Clientes, Produtos, Lojas e Metas, uma por assunto |
| **Páginas de detalhe** | Acessadas por *drillthrough* (Módulo 9), com a lista completa |
| **Sobre este relatório** | Fonte dos dados, definição de cada indicador, responsável e data da última atualização |

A página de glossário evita metade das dúvidas do tipo "como vocês calculam a margem?".

**Mostrar a data da última atualização** é um sinal de confiança. Para criar:

1. No Power Query, **Nova Fonte > Consulta em Branco**.
2. Na barra de fórmulas, digite:

```
#table(type table [AtualizadoEm = datetime], {{DateTimeZone.RemoveZone(DateTimeZone.SwitchZone(DateTimeZone.UtcNow(), -3))}})
```

3. Dê o nome `dAtualizacao`, feche e aplique.
4. Crie uma medida: `Texto Atualização = "Atualizado em " & FORMAT(MAX(dAtualizacao[AtualizadoEm]), "dd/MM/yyyy HH:mm")` e coloque em um cartão no rodapé.

O ajuste de fuso (−3) existe porque o Power BI Service roda em horário universal. Sem ele, a hora apareceria três horas adiantada. Em horário de verão ou outros fusos, ajuste o número.

### 8.9 Fundo, caixas e identidade visual

- **Fundo da página:** em **Formatar página > Tela de fundo**, escolha uma cor neutra clara (cinza muito claro) ou uma imagem de fundo feita em PowerPoint ou Canva, exportada em PNG 1280 × 720.
- **Caixas de cartão:** em vez de depender de imagem, use **Inserir > Formas > Retângulo arredondado** como base dos blocos, e mande para trás com **Exibir > Painel de Seleção**.
- **Painel de Seleção:** dê nomes claros a cada objeto ("Cartão Receita", "Seg Ano"). Quando houver 30 objetos, isso salva a vida.
- **Logotipo** no canto superior, sempre do mesmo tamanho.
- Se for reaproveitar o design, **salve como modelo**: **Arquivo > Salvar como > Modelo do Power BI (.pbit)**. Ele guarda layout, tema e medidas sem os dados.

### 8.10 Versão para celular

Em **Exibir > Layout do celular**, a aluna arrasta os visuais para uma tela vertical, escolhendo os mais importantes. Em geral entram: cartões de KPI, uma ou duas tendências e as segmentações essenciais. Matrizes e tabelas grandes não funcionam bem no celular.

### 8.11 Acessibilidade básica

- Preencha o **texto alternativo** de cada visual em **Formatar > Geral > Texto alternativo**, para leitores de tela.
- Cheque a **ordem de tabulação** (Exibir > Painel de Seleção > Ordem de tabulação) para que o teclado percorra os visuais em ordem lógica.
- Nunca use só a cor para passar informação.
- Garanta contraste forte entre o texto e o fundo.

### 8.12 Lista de verificação de qualidade

Antes de considerar uma página pronta, ela confere:

- [ ] A página responde a uma pergunta clara do briefing.
- [ ] Tem no máximo 7 a 9 visuais, sem contar segmentações e título.
- [ ] O número mais importante está no topo à esquerda.
- [ ] Todo número tem uma referência (meta, ano anterior).
- [ ] Há uma cor principal, cinzas e no máximo uma cor de alerta.
- [ ] Tudo está alinhado e com espaçamento igual.
- [ ] Os títulos dizem algo, não só nomeiam.
- [ ] Os números têm formato correto (R$, %, milhares).
- [ ] Passou no teste dos 5 segundos com outra pessoa.
- [ ] A página funciona com qualquer combinação de segmentação, sem ficar em branco.

### Exercício do Módulo 8

1. No papel, desenhe o esqueleto da página Visão Geral, antes de abrir o computador, indicando onde fica cada visual e por quê.
2. Crie o tema `Tema Gerencial` com as cores acima e aplique.
3. Refaça a página Visão Geral do Módulo 7: 16:9, fundo claro, quatro cartões com comparação, tendência mensal, ranking e matriz, tudo alinhado à grade.
4. Reescreva cada título como uma conclusão (mesmo que seja fixo, por enquanto).
5. Adicione a página "Sobre este relatório" com fonte, definições e data de atualização.
6. Faça o teste dos 5 segundos com você. Anote o que ficou confuso e corrija.
7. Salve como `Modulo08_Design.pbix`.

### Erros comuns

- Querer "aproveitar cada centímetro". Falta de espaço em branco é o erro de design mais frequente.
- Usar cores diferentes para a mesma coisa em páginas diferentes. A cor da Receita deve ser sempre a mesma.
- Gráficos 3D, sombras pesadas e fundos com imagem de foto: pioram a leitura.
- Mapas e rosca porque "ficam bonitos", sem responderem à pergunta.
- Entregar uma página sem dizer de onde vieram os dados.

## Módulo 9 — Interatividade avançada

Ao fim deste módulo, a aluna constrói relatórios que o leitor explora sozinho: desce de nível, abre detalhes, alterna visões, escolhe a métrica que quer ver e lê títulos que se atualizam. É o que transforma uma página estática em uma ferramenta de trabalho. A regra de ouro aqui é a mesma do design: **interatividade deve servir à pergunta, não enfeitar a página.**

### 9.1 Hierarquias e drill (descer de nível)

Com a hierarquia Categoria > Subcategoria > Produto criada no Módulo 4, qualquer gráfico pode ser explorado em camadas. Basta arrastar a **hierarquia inteira** (e não só a coluna) para o eixo. No canto superior do visual aparecem as setas de drill:

| Botão | O que faz |
| --- | --- |
| Seta para cima | Volta um nível |
| Seta dupla para baixo | Ativa o **modo drill**: ao clicar em uma barra, desce para o nível seguinte só daquele item |
| Garfo (duas setas bifurcadas) | **Expande todos** para o próximo nível (todas as categorias viram subcategorias) |
| Seta para baixo com linhas | Expande um nível, mantendo o contexto do nível acima |

O ensino mais eficaz: a aluna passa cinco minutos descendo e subindo na própria hierarquia, e responde "onde está o maior valor, e dentro dele, quem puxa?". Esse caminho de investigação é exatamente o que um gestor faz.

### 9.2 Dicas de ferramenta personalizadas

Ao passar o mouse sobre um ponto, o Power BI mostra uma caixinha com o valor. A caixinha pode ser uma **página de relatório inteira**, em miniatura. Isso permite mostrar, por exemplo, a tendência mensal de uma categoria só de passar o mouse sobre a barra dela.

1. Crie uma **nova página** e chame de `Dica Categoria`.
2. Em **Formatar página > Informações da página**, ative **Permitir o uso como dica de ferramenta**.
3. Em **Configurações da página de tela**, mude o tipo para **Dica de ferramenta** (a página fica pequena).
4. Coloque um gráfico de linhas com Receita por mês, e um cartão com a Margem %.
5. Arraste o campo **Categoria** para a área **Dica de ferramenta** (no painel Visualizações, em "Construir visual") da página, para ele saber qual filtro receber.
6. Volte à página principal, selecione o gráfico de barras por categoria e, em **Formatar visual > Geral > Dicas de ferramenta**, escolha o tipo **Página de relatório** e a página `Dica Categoria`.

Pronto: passar o mouse sobre "Notebooks" mostra a evolução só dos notebooks.

### 9.3 Drillthrough: do resumo para a página de detalhe

O *drillthrough* leva o leitor a outra página, já filtrada para o item em que ele clicou. É o complemento natural da página de resumo: o gestor vê que o produto X caiu e, com dois cliques, abre a ficha completa dele.

1. Crie uma página chamada `Detalhe do Produto`.
2. No painel Visualizações, arraste o campo **Produto** (de dProdutos) para a área **Drill-through**.
3. Monte a página com o que interessa sobre um produto: receita, margem, evolução mensal, melhores lojas, melhores clientes.
4. O Power BI cria sozinho um **botão de voltar** no canto superior esquerdo.
5. Na página de resumo, o leitor clica com o botão direito em qualquer produto de um gráfico ou tabela, escolhe **Drill-through > Detalhe do Produto** e chega à ficha.

O ideal é que o drillthrough herde os filtros da página de origem. Ative **Manter todos os filtros** quando quiser que a ficha respeite, por exemplo, o ano selecionado na página anterior.

### 9.4 Marcadores e o Painel de Seleção

Um **marcador** é uma fotografia do estado da página: quais visuais estão visíveis, que filtros e segmentações estão aplicados. Com marcadores, ela cria comportamentos que o Power BI não tem de fábrica.

O **Painel de Seleção** (Exibir > Painel de Seleção) lista todos os objetos da página e permite **ocultar** cada um com o ícone do olho. O trabalho em dupla é sempre o mesmo: arrumar o estado no Painel de Seleção, e depois salvar um marcador.

**Exemplo clássico: alternar entre gráfico e tabela.**

1. Coloque na mesma posição um gráfico de colunas e uma tabela com os mesmos dados.
2. No Painel de Seleção, oculte a tabela. Em **Exibir > Marcadores > Adicionar**, salve como `Ver Gráfico`.
3. Agora oculte o gráfico e mostre a tabela. Salve outro marcador, `Ver Tabela`.
4. Em **Inserir > Botões**, coloque dois botões e, no painel de formatação de cada um, ligue **Ação**, tipo **Marcador**, escolhendo o marcador correspondente.

Nas opções de cada marcador, desmarque **Dados** quando não quiser que ele mexa nos filtros e segmentações: assim a troca de visual não desfaz o que o leitor já filtrou. Mantenha apenas **Exibição** marcada.

Outros usos poderosos de marcadores:

- **Painel lateral de filtros** que abre e fecha com um ícone, liberando espaço na página.
- **Botão "Limpar filtros"**: um marcador salvo com a página sem nenhum filtro, ligado a um botão.
- **Pop-ups de ajuda**: uma caixa com a definição de cada indicador, que aparece ao clicar em um "?".

### 9.5 Botões e navegação

O menu **Inserir > Botões** oferece botões prontos (voltar, informações, ajuda, limpar). Em **Formatar botão > Ação**, o tipo define o que ele faz:

| Tipo de ação | Para quê |
| --- | --- |
| **Voltar** | Retorna à página anterior |
| **Marcador** | Aplica um marcador (alternar visuais, limpar filtros) |
| **Navegação de página** | Vai direto a outra página |
| **Drill-through** | Abre uma página de detalhe |
| **URL da Web** | Abre um site ou documento |

Para um menu completo de páginas, há o **Navegador de páginas**: **Inserir > Navegador > Navegador de páginas**. Ele cria sozinho um botão para cada página, e marca a atual. Esconda as páginas técnicas (dicas de ferramenta e drillthrough) pelo ícone de olho nas guias de página, para não aparecerem no menu.

Cada botão tem **estados** (padrão, ao passar o mouse, pressionado, desabilitado) que dão "vida" ao clique. Não exagere: dois estados bem escolhidos bastam.

### 9.6 Parâmetros de campo: o leitor escolhe a métrica

Em vez de fazer cinco gráficos quase iguais (um por métrica), cria-se **um** e deixa-se o leitor escolher o que ver.

1. **Modelagem > Novo parâmetro > Campos.**
2. Nome: `Métrica`. Em **Adicionar e reordenar campos**, selecione as medidas Receita, Lucro Bruto, Quantidade Vendida e Margem Bruta %.
3. Deixe marcada **Adicionar segmentação a esta página** e clique em Criar.
4. O Power BI cria uma tabela especial e uma segmentação. Arraste o campo **Métrica** para os **Valores** de um gráfico de colunas.

Ao mexer na segmentação, o gráfico troca de medida na hora. O mesmo truque funciona com **dimensões**: um segundo parâmetro `Dimensão` com Categoria, Região e Loja deixa o leitor escolher o eixo do gráfico. Com dois parâmetros e um único gráfico, a aluna entrega uma ferramenta de exploração completa em um espaço enxuto.

O código gerado pelo Power BI tem esta forma (não precisa escrever, apenas reconhecer):

```
Métrica = {
    ("Receita", NAMEOF('_Medidas'[Receita]), 0),
    ("Lucro Bruto", NAMEOF('_Medidas'[Lucro Bruto]), 1)
}
```

### 9.7 Títulos e textos dinâmicos

Um título fixo não acompanha o filtro. O dinâmico sim. Para ligar um título a uma medida, clique no visual > **Formatar visual > Geral > Título > Texto** e clique no botão **fx** ao lado, escolhendo **Valor do campo** e a medida de texto.

```
Título Receita =
"Receita de " & SELECTEDVALUE(dCalendario[Ano], "todos os anos")
    & ": " & FORMAT([Receita], "R$ #,##0")

Título Meta =
IF([Atingimento da Meta %] >= 1, "Meta batida: ", "Abaixo da meta: ")
    & FORMAT([Atingimento da Meta %], "0%")
    & " de atingimento"
```

O segundo exemplo é o título que **conclui**, pedido no Módulo 8, que muda sozinho de acordo com o resultado. Se o leitor selecionar apenas uma loja, o título se adapta.

### 9.8 Ferramentas de análise do próprio Power BI

Além de montar visuais, o Power BI ajuda a **investigar**:

- **Painel Analítico** (ícone de lupa nas opções de formatação de gráficos de linhas e colunas): adiciona linhas de **média, mediana, mínimo, máximo, meta (constante)**, **linha de tendência**, **previsão** e **detecção de anomalias**. A linha de meta fixa em um gráfico de colunas é um dos usos mais pedidos por gestores.
- **Analisar > Explicar o aumento (ou a queda):** clique com o botão direito em uma barra e escolha. O Power BI procura os fatores que mais contribuíram para a mudança.
- **Árvore de decomposição:** visual que deixa o leitor abrir um número em causas, escolhendo a dimensão a cada passo. Ótimo para reuniões de análise.
- **Influenciadores principais:** descobre quais campos mais influenciam um resultado (por exemplo, o que mais pesa na margem alta).
- **Narrativa inteligente:** gera um resumo em texto do que o gráfico mostra. Sempre revise antes de publicar.

Um aviso importante: o recurso **Perguntas e Respostas (Q&A)**, que permitia digitar perguntas em linguagem natural, será totalmente desativado em dezembro de 2026, daqui a poucas semanas, segundo o [anúncio oficial da Microsoft](https://powerbi.microsoft.com/blog/deprecating-power-bi-qa). A substituição indicada é o **Copilot**. Por isso, não construa relatórios novos dependendo do visual de Q&A, e troque os que já o usam.

### 9.9 Cálculos visuais

Nas versões recentes do Power BI Desktop, existe o **cálculo visual**: uma fórmula DAX escrita **dentro de um visual**, que enxerga só os campos daquele visual, e não o modelo todo. Fica ideal para acumulados e comparações linha a linha, sem criar uma medida global.

1. Selecione o visual (por exemplo, uma tabela com Mês e Receita).
2. Clique em **Novo cálculo visual** na faixa de opções.
3. Escreva:

```
Acumulado = RUNNINGSUM([Receita])
Média Móvel = MOVINGAVERAGE([Receita], 3)
```

Se a opção não aparecer, atualize o Power BI Desktop para a versão mais recente. Para o curso, os cálculos visuais são um bônus: as medidas tradicionais (Módulos 5 e 6) continuam sendo a base e funcionam em qualquer visual.

### 9.10 Visuais de terceiros

Em **Inserir > Mais visuais > Do AppSource**, há centenas de visuais criados por terceiros (Gantt, funil avançado, diagrama de Sankey, entre outros). Regras de prudência:

- Prefira os que têm a marca **Certificado**, que passaram por revisão de segurança da Microsoft.
- Em empresas, verifique com o time de TI: algumas organizações bloqueiam visuais de terceiros.
- Evite depender de um visual obscuro para algo crítico. Se o autor abandonar, o relatório quebra.

### Exercício do Módulo 9

No arquivo `Modulo08_Design.pbix`, implemente, nesta ordem:

1. **Drill:** transforme o gráfico de categorias em um gráfico que desce até o produto, usando a hierarquia.
2. **Dica de ferramenta:** crie a página `Dica Categoria` e ligue ao gráfico de categorias.
3. **Drillthrough:** crie `Detalhe do Produto` e teste a navegação a partir da página Visão Geral.
4. **Marcadores:** crie o alternador entre gráfico e tabela e um botão "Limpar filtros".
5. **Parâmetro de campo:** crie `Métrica` e use em um único gráfico de colunas.
6. **Títulos dinâmicos:** aplique `Título Receita` e `Título Meta`.
7. **Navegação:** insira um navegador de páginas e esconda as páginas técnicas.
8. Salve como `Modulo09_Interatividade.pbix`.

### Checklist de domínio

- [ ] Descê e subo em uma hierarquia sem me perder.
- [ ] Criei uma página de dica de ferramenta e uma de drillthrough.
- [ ] Monto um alternador com dois marcadores e dois botões.
- [ ] Sei por que desmarcar "Dados" em um marcador de visibilidade.
- [ ] Criei um parâmetro de campo e ele troca a métrica de um visual.
- [ ] Escrevo títulos dinâmicos com medidas de texto.

### Erros comuns

- **Marcador que "desfaz" a escolha do leitor**, porque a opção Dados estava marcada.
- **Objetos sobrepostos sem nome no Painel de Seleção**, o que torna impossível manter o relatório meses depois.
- **Drillthrough que não aparece no menu:** o campo precisa estar no visual de origem, e a página de destino precisa ter o mesmo campo na área de drill-through.
- **Excesso de botões e animações.** Se o leitor precisa de instruções para usar o relatório, ele está complicado demais.

## Módulo 10 — Power BI Service: publicar, atualizar e compartilhar

Ao fim deste módulo, o relatório sai do computador da aluna e chega aos gestores, atualizado automaticamente e com cada pessoa vendo só o que pode ver. Um dashboard que ninguém consegue abrir ou que mostra dados de ontem perde a confiança rápido. Este módulo ensina a manter o painel vivo.

> **Atenção sobre licenças.** O Desktop é gratuito, mas publicar em espaços de trabalho compartilhados e distribuir para outras pessoas exige uma licença paga (Pro, Premium por usuário ou capacidade Fabric), e a conta precisa ser **corporativa ou escolar**. Regras e preços mudam. Antes de decidir qualquer compra, confirme na página oficial de licenciamento da Microsoft. Se ela ainda não tem acesso, estude os conceitos aqui e pratique com a conta da empresa ou em demonstração.

### 10.1 Publicar o relatório

1. No Desktop, com o arquivo pronto e salvo, clique em **Início > Publicar**.
2. Entre com a conta corporativa ou escolar, se pedir.
3. Escolha o **espaço de trabalho** de destino (**Meu espaço de trabalho** é só dela; um espaço de equipe é compartilhado).
4. Aguarde a mensagem de sucesso e clique no link para abrir no navegador.

O Power BI cria **dois itens** no Service, com o mesmo nome: o **relatório** (as páginas e visuais) e o **modelo semântico** (os dados, as relações e as medidas). Essa separação é importante: a atualização de dados e a segurança se configuram no **modelo semântico**, e a distribuição, no relatório.

### 10.2 Conhecendo o Service

O endereço é **app.powerbi.com**. As áreas principais, na barra lateral:

| Área | Para quê |
| --- | --- |
| **Início** | Itens recentes e favoritos |
| **Procurar** | Tudo que foi compartilhado com a pessoa |
| **Espaços de trabalho** | As pastas de trabalho: onde cada projeto vive |
| **Aplicativos** | Pacotes de relatórios publicados para o público final |

No Service é possível **editar** um relatório (alterar visuais, criar páginas), mas as **mudanças no modelo** (relacionamentos, medidas complexas, Power Query) são feitas no Desktop. Para a maturidade do trabalho, defina uma regra: **o Desktop é a fonte da verdade**, e o Service é a vitrine. Editar nos dois lugares gera versões divergentes.

### 10.3 Espaços de trabalho e funções

Um **espaço de trabalho** (*workspace*) agrupa modelos, relatórios e painéis de um projeto ou equipe. O acesso se dá por **funções**:

| Função | Pode |
| --- | --- |
| **Administrador** | Tudo, inclusive gerenciar pessoas e excluir o espaço |
| **Membro** | Publicar, editar, compartilhar e gerenciar conteúdo |
| **Colaborador** | Publicar e editar o conteúdo, sem gerenciar acessos |
| **Visualizador** | Só ver, e respeitando a segurança em nível de linha |

Prática recomendada: **poucas pessoas editam; muitas visualizam**. Quem só consome o relatório deveria ser Visualizador ou receber o conteúdo por um aplicativo (10.5), nunca Membro. Um espaço com "todo mundo editor" vira bagunça rapidamente.

### 10.4 Atualização automática de dados

Os dados dentro do relatório publicado são uma cópia do momento da publicação. Para que se atualizem sozinhos, configura-se a **atualização agendada** do modelo semântico.

**Caminho:** no espaço de trabalho, ao lado do modelo semântico, clique nos três pontos > **Configurações** > **Atualização**.

O que precisa estar certo, nesta ordem:

1. **Credenciais da fonte de dados.** Em **Credenciais da fonte de dados**, clique em *Editar credenciais* e escolha o método de autenticação (conta organizacional, básica, anônima). Se a senha mudar, a atualização para de funcionar.
2. **A fonte precisa estar acessível** pelo Service. Aqui está a bifurcação mais importante do módulo:

| Onde está o dado | O que é preciso |
| --- | --- |
| **Nuvem** (SharePoint, OneDrive corporativo, banco de dados em nuvem, APIs públicas) | Apenas as credenciais. Funciona sem instalação extra. |
| **Local** (arquivo no computador, servidor SQL interno, rede da empresa) | Um **gateway de dados local** instalado em uma máquina que fica ligada e enxerga a fonte |

3. **Agendamento:** ligue **Manter seus dados atualizados**, escolha frequência (diária ou semanal), fuso horário e os horários. No plano Pro há um limite de oito atualizações agendadas por dia; capacidades dedicadas permitem mais. Confirme os limites atuais na documentação da Microsoft.
4. **Notificações de falha:** marque para receber um e-mail quando a atualização falhar, e inclua o responsável pelo relatório.

**Histórico:** nos três pontos do modelo, **Atualizar > Histórico de atualização** mostra cada tentativa, com hora, duração e o erro, se houve.

**Gateway de dados local, em resumo.** É um programa gratuito, instalado em um computador (de preferência um servidor) que fica ligado. Ele funciona como uma ponte segura entre os dados locais e o Service. Depois de instalado e entrando com a conta, ela **adiciona a fonte** em **Configurações > Gateways e conexões**, e então associa o modelo semântico à conexão. Existem dois modos: o **padrão**, para uso em equipe e atualização agendada, e o **pessoal**, para uso individual. Use o padrão sempre que o painel for ser compartilhado.

**O caminho mais simples e robusto:** mova as planilhas para um **SharePoint ou OneDrive corporativo**, aponte o Power BI para elas pela conexão de SharePoint, e a atualização funciona sem gateway, e sem depender de um computador ligado.

### 10.5 Distribuir o relatório

Existem várias maneiras de entregar, e a escolha certa depende de quantas pessoas vão ver:

| Forma | Quando usar | Observação |
| --- | --- | --- |
| **Compartilhar** (link ou e-mail) | Poucas pessoas, de forma pontual | Quem recebe também precisa de licença adequada, salvo se o conteúdo estiver em capacidade que permita |
| **Aplicativo** | Dezenas ou centenas de pessoas, o caminho recomendado | Pacote publicado, com públicos (*audiences*), navegação e versão controlada |
| **Incorporar no Teams ou SharePoint** | A equipe já trabalha nesses lugares | O relatório aparece dentro da guia |
| **Assinatura por e-mail** | Receber um resumo periódico (imagem e link) | Configure em *Assinar* no relatório |
| **Exportar** (PDF, PowerPoint) | Anexar em uma apresentação | É uma foto, perde a interatividade |
| **Analisar no Excel** | Quem prefere tabela dinâmica sobre o modelo oficial | Mantém uma única versão dos números |
| **Publicar na Web** | **Quase nunca.** Torna o relatório **público**, visível por qualquer pessoa na internet | Nunca use com dados internos ou confidenciais |

**Criando um aplicativo, passo a passo:**

1. No espaço de trabalho, clique em **Criar aplicativo**.
2. Em **Configuração**, dê nome, descrição e uma cor.
3. Em **Conteúdo**, adicione os relatórios que farão parte e organize a **navegação** (quais páginas e em qual ordem).
4. Em **Público**, defina quem recebe: grupos de e-mail ou pessoas, e ajuste o que cada público enxerga.
5. **Publicar aplicativo.** Para atualizar depois, volte ao espaço e clique em **Atualizar aplicativo**.

A grande vantagem: ela continua editando o relatório no espaço de trabalho com tranquilidade, e **os usuários só veem a mudança quando ela atualiza o aplicativo**. Funciona como um ambiente de rascunho e um de produção.

### 10.6 Segurança em nível de linha (RLS)

Nem todo gestor deve ver todos os dados. O gerente da região Sul não precisa ver o faturamento do Nordeste. A **segurança em nível de linha** (*Row-Level Security*, RLS) restringe as linhas que cada pessoa vê, usando uma regra DAX aplicada a uma tabela. Um único relatório atende todos, mostrando números diferentes para cada um.

**RLS estática, passo a passo (no Desktop):**

1. **Modelagem > Gerenciar funções > Nova.**
2. Nome: `Sul`. Selecione a tabela **dLojas** e escreva o filtro DAX: `[Regiao] = "Sul"`.
3. Salve. Repita uma função para cada região.
4. **Teste** em **Modelagem > Exibir como**, marcando a função `Sul`. O relatório mostra o que um gerente do Sul veria. Teste sempre antes de publicar.
5. Publique. No Service, em **Segurança** do modelo semântico, adicione as pessoas a cada função.

**RLS dinâmica**, mais prática, usa o **e-mail de quem está vendo**. Imagine que dLojas tenha uma coluna `EmailGerente`. Uma única função resolve tudo:

```
[EmailGerente] = USERPRINCIPALNAME()
```

Cada gerente, ao abrir o relatório, vê só as lojas em que seu e-mail consta. Para novos gerentes, basta incluir o e-mail na planilha, sem mexer na função. Em modelos maiores, usa-se uma tabela separada de acesso (usuário e região) ligada às dimensões, o que exige configurar o filtro de segurança nos dois sentidos; fica como estudo do Módulo 11.

**Pontos de atenção:**

- A RLS só vale para quem tem a função **Visualizador** (ou acessa por aplicativo). **Administradores, Membros e Colaboradores do espaço enxergam tudo**, porque podem editar.
- A RLS filtra **linhas**, e não colunas. Para esconder colunas sensíveis, use segurança em nível de objeto (avançado).
- Ela não substitui bom senso: não coloque no modelo dados que ninguém do público pode ver.

### 10.7 Painéis (dashboards) do Service, alertas e celular

No Service, **painel** é uma tela única com blocos fixados de vários relatórios. Em um visual do relatório, clique no ícone de **alfinete** para fixá-lo em um painel. Painéis são úteis para reunir indicadores de projetos diferentes em uma só página de abertura. Para a maioria dos casos, um relatório bem desenhado dentro de um aplicativo resolve, e o painel é opcional.

- **Alertas de dados:** em um cartão fixado em painel, o usuário pode definir um alerta ("me avise se a Receita do dia ficar abaixo de X") e receber notificação.
- **Aplicativo móvel:** o Power BI Mobile (iOS e Android) abre os relatórios usando o **layout do celular** criado no Módulo 8.

### 10.8 Governança básica

Quanto mais relatórios a empresa cria, mais importante fica manter a ordem:

- **Convencione nomes**: `Vendas - Visão Gerencial`, e não `Relatório final v3 (1)`.
- **Certifique ou promova** o modelo semântico oficial (menu do item > Configurações > Endosso). Isso orienta as pessoas para o conjunto de dados confiável e evita dezenas de cópias.
- **Reutilize modelos:** vários relatórios podem se conectar ao mesmo modelo semântico publicado (conexão ativa, vista no Módulo 2).
- **Documente** responsável, fonte e regra de atualização em uma página "Sobre" no relatório.
- Em empresas, **rótulos de confidencialidade** (Microsoft Purview) podem ser aplicados aos itens. Pergunte ao time de TI as políticas.

### Exercício do Módulo 10

1. Mova a planilha BaseCurso\_PowerBI.xlsx para uma pasta do OneDrive ou SharePoint corporativo e reconecte o relatório por essa fonte.
2. Publique `Modulo09_Interatividade.pbix` em um espaço de trabalho.
3. Configure a atualização agendada, com e-mail em caso de falha, e force uma atualização manual para testar. Confira o histórico.
4. Crie uma função de RLS para uma região e teste com **Exibir como**.
5. Crie um **aplicativo** com um público e compartilhe com uma pessoa de teste. Peça que ela abra pelo celular.
6. Salve como `Modulo10_Publicado.pbix`.

### Checklist de domínio

- [ ] Explico a diferença entre relatório e modelo semântico.
- [ ] Sei quando o gateway é necessário e quando não é.
- [ ] Configurei atualização agendada e li o histórico.
- [ ] Criei um aplicativo e entendo por que ele é melhor que compartilhar para muitas pessoas.
- [ ] Criei e testei uma função de RLS.
- [ ] Sei por que nunca usar Publicar na Web com dados internos.

### Erros comuns

- **Atualização falhando por credencial vencida** ou por mudança de caminho do arquivo. Quase sempre é o primeiro lugar onde olhar.
- **Arquivo na máquina pessoal**, e o computador desligado na hora da atualização.
- **Dar função de Membro a quem só precisa ver**, o que ignora a RLS e deixa a pessoa editar o relatório.
- **Esquecer de testar com Exibir como** e descobrir o erro de segurança em produção.
- **Editar o mesmo relatório no Desktop e no Service** e perder alterações na próxima publicação.

## Módulo 11 — Nível avançado: M, DAX profissional, desempenho e ferramentas

Ao fim deste módulo, a aluna escreve transformações em linguagem M, resolve análises gerenciais clássicas (curva ABC, seletores de período, grupos de cálculo), mede e melhora a velocidade do modelo e conhece as ferramentas usadas por profissionais. Este módulo só deve começar depois que os Módulos 1 a 10 estiverem sólidos. É uma biblioteca de técnicas: use os tópicos em qualquer ordem, conforme a necessidade dos projetos dela.

### 11.1 Linguagem M do Power Query

Todo clique no Power Query vira código M. Para ver o código completo de uma consulta, abra **Exibir > Editor Avançado**. A estrutura é sempre `let ... in`: cada linha entre `let` e `in` é uma etapa, e o que vem depois do `in` é o resultado final.

```
let
    Origem = Excel.Workbook(File.Contents(CaminhoArquivo), null, true),
    Tabela = Origem{[Item = "fVendas", Kind = "Sheet"]}[Data],
    Cabecalho = Table.PromoteHeaders(Tabela, [PromoteAllScalars = true]),
    Tipos = Table.TransformColumnTypes(
        Cabecalho,
        {{"Data", type date}, {"Quantidade", Int64.Type}},
        "pt-BR"
    ),
    SemVazios = Table.SelectRows(Tipos, each [Quantidade] <> null)
in
    SemVazios
```

Como ler: cada etapa recebe o resultado da anterior pelo nome. `CaminhoArquivo` é um parâmetro criado no Módulo 2. A lista de etapas que o painel mostra é exatamente essa sequência de nomes.

**Conceitos para dominar:**

| Conceito | O que é | Exemplo |
| --- | --- | --- |
| **Tabela** | Linhas e colunas | `Table.SelectRows(...)` |
| **Lista** | Sequência de valores, entre chaves | `{1, 2, 3}` |
| **Registro** | Conjunto de campos com nome, entre colchetes | `[Nome = "Ana", Idade = 30]` |
| **`each`** | Atalho para uma função de um argumento; `_` é o valor atual | `each [Valor] > 100` |
| **`try ... otherwise`** | Trata erros sem quebrar a consulta | `try Number.FromText(x) otherwise null` |

**Criar uma função reutilizável.** Exemplo: converter valores como "R$ 1.234,56" em números. Em **Nova Fonte > Consulta em Branco**, abra o Editor Avançado e cole:

```
(texto as text) as nullable number =>
let
    Limpo = Text.Trim(Text.Replace(Text.Replace(texto, "R$", ""), ".", "")),
    Numero = try Number.FromText(Limpo, "pt-BR") otherwise null
in
    Numero
```

Dê o nome `fnValorBR`. Depois, em qualquer consulta, use **Adicionar Coluna > Invocar Função Personalizada** e escolha a coluna de texto. A mesma limpeza passa a valer em todo o projeto, e uma correção na função corrige todos os usos.

Outros recursos úteis do M:

- **Calendário em M:** `List.Dates(#date(2024,1,1), 730, #duration(1,0,0,0))` gera 730 datas, que viram tabela com **Para a Tabela**.
- **Data de hoje:** `Date.From(DateTime.LocalNow())`.
- **Mesclar várias abas** de um arquivo com `Table.Combine`.
- **Consultar uma API paginada**, com função que recebe o número da página e lista de chamadas (`List.Generate`).

### 11.2 Query folding: deixar o banco trabalhar

Quando a fonte é um banco de dados, o Power Query pode **traduzir suas etapas para SQL** e deixar o servidor filtrar e agrupar antes de trazer os dados. Isso se chama **query folding**, e faz a diferença entre carregar 10 milhões de linhas e carregar 200 mil.

- **Como verificar:** clique com o direito em uma etapa. Se **Exibir Consulta Nativa** estiver habilitado, a etapa é traduzida. Se estiver cinza, o folding foi **quebrado** nessa etapa (ou antes dela).
- **O que quebra o folding:** colunas personalizadas com funções sem equivalente em SQL, mesclas com fontes diferentes, **Instrução SQL** digitada à mão na conexão e certas transformações de texto.
- **Estratégia:** faça primeiro as etapas que dobram (selecionar colunas, filtrar linhas, tipos, agrupar). Deixe as etapas que quebram para o final.
- O folding é pré-requisito para a **atualização incremental** (11.6).

Em arquivos Excel e CSV não existe folding (não há servidor). Ele só importa para bancos de dados e algumas fontes em nuvem.

### 11.3 DAX avançado: tabelas virtuais

Até aqui, o DAX devolveu **números**. O nível profissional usa **tabelas virtuais**: tabelas criadas na memória durante o cálculo, guardadas em variáveis.

| Função | O que faz |
| --- | --- |
| `VALUES`, `DISTINCT` | Lista de valores únicos de uma coluna, respeitando os filtros |
| `ALL`, `ALLSELECTED` | Lista de valores ignorando filtros (Módulo 6) |
| `ADDCOLUMNS` | Acrescenta colunas calculadas a uma tabela virtual |
| `SELECTCOLUMNS` | Cria uma tabela com colunas escolhidas |
| `SUMMARIZE`, `SUMMARIZECOLUMNS` | Agrupa e resume, como um "agrupar por" |
| `CROSSJOIN` | Todas as combinações de duas tabelas |
| `UNION`, `EXCEPT`, `INTERSECT` | Operações de conjuntos |
| `TOPN` | As N primeiras linhas por um critério |
| `TREATAS` | Aplica uma lista de valores como filtro em outra coluna, sem relacionamento físico |

O padrão de uso: monte uma tabela virtual, calcule algo por linha, e agregue.

**Exemplo: curva ABC (Pareto).** Pergunta clássica de estoque e vendas: quais poucos produtos geram a maior parte da receita?

```
Receita Acumulada Produto =
VAR _ReceitaAtual = [Receita]
VAR _Produtos = ALLSELECTED(dProdutos[Produto])
RETURN
    SUMX(
        FILTER(_Produtos, [Receita] >= _ReceitaAtual),
        [Receita]
    )

% Acumulado =
DIVIDE(
    [Receita Acumulada Produto],
    CALCULATE([Receita], ALLSELECTED(dProdutos[Produto]))
)

Classe ABC =
SWITCH(
    TRUE(),
    [% Acumulado] <= 0.8, "A",
    [% Acumulado] <= 0.95, "B",
    "C"
)
```

Leitura: para cada produto, soma a receita de todos os produtos que vendem **tanto ou mais** que ele. Dividido pelo total, dá o percentual acumulado, e a classe A reúne os que somam até 80%. Mostre em uma tabela ordenada por Receita decrescente, com o ranking ao lado.

**Exemplo: seletor de período com tabela desconectada.** O gestor escolhe se quer ver o mês, o acumulado do ano ou os últimos 12 meses, e **um só gráfico** reage.

1. **Inserir dados** (ou **Modelagem > Nova tabela**) com `dPeriodo = DATATABLE("Periodo", STRING, {{"Mês"}, {"Acumulado no Ano"}, {"Últimos 12 Meses"}})`.
2. **Não crie relacionamento** com nenhuma outra tabela. Ela é "desconectada" de propósito.
3. Coloque `dPeriodo[Periodo]` em uma segmentação e escreva:

```
Receita no Período =
SWITCH(
    SELECTEDVALUE(dPeriodo[Periodo], "Mês"),
    "Mês", [Receita],
    "Acumulado no Ano", [Receita YTD],
    "Últimos 12 Meses", [Receita Últimos 12 Meses],
    [Receita]
)
```

**Exemplo: TREATAS, filtro sem relacionamento.**

```
Receita das Lojas Escolhidas =
CALCULATE(
    [Receita],
    TREATAS(VALUES(dListaLojas[Loja]), dLojas[Loja])
)
```

A coluna de dListaLojas, de uma tabela solta, passa a filtrar dLojas como se existisse um relacionamento. É muito usada para comparar grupos que o usuário monta na hora.

### 11.4 Grupos de cálculo

Um problema comum: ela tem 10 medidas (Receita, Lucro, Quantidade...) e quer, para cada uma, as versões Acumulado no Ano, Ano Anterior e Variação %. São 30 medidas para manter. Com **grupos de cálculo**, escreve-se a lógica de tempo **uma vez**, e ela se aplica a qualquer medida.

1. Na exibição **Modelo**, clique em **Novo grupo de cálculo**. O Power BI avisa que desabilitará as medidas implícitas; confirme.
2. Nome do grupo: `Inteligência de Tempo`. Nome da coluna: `Período`.
3. Crie os itens, cada um com uma expressão:

| Item | Expressão |
| --- | --- |
| **Atual** | `SELECTEDMEASURE()` |
| **Acumulado no Ano** | `CALCULATE(SELECTEDMEASURE(), DATESYTD(dCalendario[Data]))` |
| **Ano Anterior** | `CALCULATE(SELECTEDMEASURE(), SAMEPERIODLASTYEAR(dCalendario[Data]))` |
| **Variação %** | `VAR _Atual = SELECTEDMEASURE() VAR _Ant = CALCULATE(SELECTEDMEASURE(), SAMEPERIODLASTYEAR(dCalendario[Data])) RETURN DIVIDE(_Atual - _Ant, _Ant)` |

4. Para o item Variação %, ajuste a **expressão de formato dinâmica** para `"0.0%"`, assim o resultado aparece como percentual, e não no formato da medida original.
5. Coloque a coluna **Período** como **colunas de uma matriz** e as medidas nas linhas. Em um passo, todas as medidas ganham todas as visões de tempo.

Cuidados: a ordem de aplicação importa quando há mais de um grupo; medidas de razão (como Margem %) precisam ser testadas; e grupos de cálculo não aparecem dentro das medidas, apenas no visual. Use quando o número de medidas justificar.

### 11.5 Modelagem avançada

- **Muitos para muitos com tabela ponte.** Se um produto pertence a várias campanhas e cada campanha tem vários produtos, crie uma tabela ponte (produto, campanha) e relacione cada lado a ela com 1:\*. Em vez de *:* direto.
- **Dimensões com papel duplo** (role-playing): uma única dCalendario para Data do Pedido e Data de Entrega, com um relacionamento ativo e outro inativo, ou duas cópias da dimensão.
- **Hierarquias pai-filho** (organograma, plano de contas): use `PATH` e `PATHITEM` para achatar a hierarquia em níveis.
- **Modelos compostos:** mistura de tabelas Importadas e DirectQuery no mesmo modelo, com o modo **Dual** nas dimensões.
- **Tabelas agregadas:** uma tabela resumida em memória responde as consultas comuns, e a tabela detalhada só é consultada quando necessário.
- **Saldos e estoques (medidas semiaditivas):** um estoque não se soma pelo tempo; use o último valor do período com `LASTNONBLANK` ou `CLOSINGBALANCEMONTH`.

### 11.6 Desempenho: medir antes de otimizar

Regra de ouro: **não otimize no escuro.** Primeiro se mede, depois se corrige o que de fato é lento.

**Analisador de Desempenho** (Exibir > Analisador de Desempenho):

1. Clique em **Iniciar gravação**, depois em **Atualizar visuais**.
2. A lista mostra, para cada visual, o tempo gasto em três partes: **Consulta DAX** (o cálculo), **Exibição visual** (o desenho) e **Outro** (espera).
3. Os visuais mais lentos ficam no topo. Clique em **Copiar consulta** para estudar o DAX no DAX Studio.

Se o tempo está na Consulta DAX, o problema é a **medida ou o modelo**. Se está na Exibição visual, o problema é o **visual** (muitos pontos, muitas categorias).

**Reduza o tamanho do modelo:**

- Remova colunas que não são usadas. Cada coluna ocupa memória.
- Colunas de **alta cardinalidade** (muitos valores diferentes) pesam muito: números de pedido, GUIDs, textos longos, data e hora com segundos. Separe data e hora, ou arredonde.
- Troque colunas calculadas em DAX por colunas feitas no Power Query ou no banco.
- Use tipos de dados corretos. Número inteiro ocupa menos que texto.
- Mantenha **data/hora automática desligada**.

**Acelere medidas e relatórios:**

- Use **variáveis** para não repetir cálculos.
- Evite `FILTER` sobre tabelas fato inteiras; filtre colunas com filtros simples no `CALCULATE`.
- Prefira relacionamentos **1:* com direção única*\*.
- Limite a 8 a 10 visuais por página; cada visual é uma consulta.
- Em Formatar página, use o botão **Aplicar todos os filtros** quando houver muitas segmentações, para evitar recalcular a cada clique.

**Atualização incremental.** Quando a fato tem milhões de linhas e crescem todo dia, recarregar tudo é desperdício. A atualização incremental atualiza apenas o período recente. Passo a passo:

1. No Power Query, crie dois parâmetros do tipo **Data/Hora** com os nomes exatos `RangeStart` e `RangeEnd`.
2. Na consulta da fato, filtre a coluna de data com: maior ou igual a `RangeStart` **e** menor que `RangeEnd`. O tipo da coluna deve ser compatível (data/hora).
3. Clique com o direito na tabela, no painel Dados > **Atualização incremental**, e defina, por exemplo, guardar os dados dos últimos 3 anos e atualizar apenas os últimos 7 dias.
4. Publique. A primeira atualização no Service carrega tudo; as seguintes são rápidas.

Funcionará melhor se o **query folding** estiver ativo na consulta (11.2), e a fonte precisa ter uma coluna de data confiável.

### 11.7 Ferramentas externas dos profissionais

Estas ferramentas ampliam o que o Power BI Desktop entrega. Todas gratuitas nas versões básicas; baixe sempre do site oficial de cada projeto.

| Ferramenta | Para quê |
| --- | --- |
| **DAX Studio** | Escrever e depurar consultas DAX, medir tempos, analisar o tamanho do modelo (VertiPaq Analyzer) |
| **Tabular Editor** (versão 2 gratuita) | Editar o modelo em massa, grupos de cálculo, regras de boas práticas |
| **ALM Toolkit** | Comparar duas versões de um modelo e mesclar mudanças |
| **Bravo (SQLBI)** | Analisar o modelo, formatar código DAX e gerar tabela calendário |
| **DAX Formatter** | Deixar fórmulas legíveis |

### 11.8 Trabalho profissional: projetos, TMDL e versionamento

O Power BI evoluiu para um fluxo mais próximo do desenvolvimento de software. Para equipes que mantêm relatórios por anos, vale conhecer:

- **Projeto do Power BI (PBIP):** em vez de um único arquivo .pbix binário, salva o relatório e o modelo como **pastas de arquivos de texto**. Assim dá para usar **Git** (controle de versão): ver o que mudou, voltar atrás e trabalhar em equipe. A Microsoft anunciou que, desde janeiro de 2026, novos relatórios usam o formato de relatório **PBIR** por padrão ([blog do Power BI](https://powerbi.microsoft.com/pt-br/blog/author/ruiromano)).
- **Exibição TMDL** no Desktop: mostra e edita o modelo como código-texto. É ótimo para criar muitas medidas de uma vez, ou copiar partes de um modelo para outro.
- **Pipelines de implantação:** movem conteúdo entre ambientes de **Desenvolvimento, Teste e Produção** (disponível conforme licença).
- **IA e agentes:** a Microsoft vem adicionando recursos de Copilot e de agentes para criar e modificar modelos. São úteis para rascunho, mas **todo número gerado por IA deve ser conferido** contra uma fonte conhecida antes de ir para a diretoria. As regras de disponibilidade e licença mudam com frequência.

### 11.9 Boas práticas de um modelo profissional

- [ ] Esquema em estrela, com prefixos f e d e nomes padronizados.
- [ ] Tabela calendário própria, marcada como tabela de datas.
- [ ] Todas as chaves e colunas técnicas ocultas.
- [ ] Medidas em tabela dedicada, em pastas de exibição, com formato e descrição.
- [ ] Sem colunas calculadas onde uma medida resolve.
- [ ] Relacionamentos 1:\* de direção única, sem *:* desnecessário.
- [ ] Parâmetros para caminhos e servidores.
- [ ] Documentação: página "Sobre" e descrições das medidas principais.
- [ ] Testes: números conferidos contra a fonte original em ao menos três recortes (total, por mês e por categoria).

### Exercício do Módulo 11

1. **M:** crie a função `fnValorBR` e aplique à coluna Valor da aba Vendas\_Sujo do arquivo de exercício do Módulo 3.
2. **DAX:** monte a curva ABC de produtos (Receita, % Acumulado e Classe ABC) em uma tabela ordenada.
3. **DAX:** crie o seletor de período com a tabela `dPeriodo`.
4. **Grupo de cálculo:** crie `Inteligência de Tempo` e monte uma matriz com Receita e Lucro Bruto pelas visões Atual, Acumulado no Ano, Ano Anterior e Variação %.
5. **Desempenho:** rode o Analisador de Desempenho na página Visão Geral, anote os três visuais mais lentos e proponha uma melhoria para cada um.
6. **Opcional:** conecte o DAX Studio e rode o analisador de tamanho do modelo; liste as 5 colunas que mais pesam.
7. Salve como `Modulo11_Avancado.pbix`.

### Checklist de domínio

- [ ] Leio e edito uma consulta no Editor Avançado.
- [ ] Crio uma função M reutilizável.
- [ ] Verifico se o query folding está ocorrendo.
- [ ] Escrevo medidas com tabelas virtuais.
- [ ] Crio um grupo de cálculo de inteligência de tempo.
- [ ] Uso o Analisador de Desempenho para achar o gargalo de verdade.
- [ ] Explico a atualização incremental e suas condições.

### Erros comuns

- **Otimizar sem medir:** mexer em uma medida que gastava 10 ms e deixar o gargalo de 4 s intacto.
- **Instrução SQL manual** que desliga o query folding, e depois estranhar que a atualização incremental não funciona.
- **Grupo de cálculo sem testar as medidas de razão**, que mostram números sem sentido.
- **Curva ABC** sem entender que o resultado muda com as segmentações da página (por causa do `ALLSELECTED`).
- **Baixar ferramentas externas de sites não oficiais.**

## Módulo 12 — Projetos finais: dashboards gerenciais completos

Ao fim deste módulo, a aluna entrega três dashboards completos, do briefing à publicação, usando tudo o que aprendeu. Agora a técnica de ensino muda: você deixa de explicar e passa a ser o **cliente**. Ela apresenta, você pergunta "e se eu quiser ver por região?", "de onde vem esse número?", "por que caíu?". É assim que o aprendizado vira hábito profissional.

### 12.1 Projeto 1: Dashboard Comercial (guiado)

Usa a base BaseCurso\_PowerBI.xlsx. Ela já tem os módulos anteriores como etapas intermediárias, então este projeto é a versão final, limpa e completa.

**Briefing (escreva junto com ela):**

| Item | Resposta |
| --- | --- |
| Usuário | Diretora comercial e gerentes regionais |
| Decisão | Onde reforçar equipe, estoque e promoção no próximo trimestre |
| Perguntas | Estamos crescendo? Quem está abaixo da meta? Quais produtos sustentam o resultado? Estamos ganhando clientes? |
| Frequência | Semanal, em reunião de 20 minutos |
| Dispositivos | Notebook e celular |

**Estrutura de páginas:**

| Página | Pergunta que responde | Visuais sugeridos |
| --- | --- | --- |
| **1. Resumo Executivo** | Como estamos? | 4 cartões (Receita, Lucro Bruto, Margem %, Meta atingida) com comparação; tendência mensal contra ano anterior; barras de região contra meta; título dinâmico que conclui |
| **2. Vendas** | O que sustenta o resultado? | Matriz Categoria > Subcategoria por ano; curva ABC de produtos; Top 5 e Bottom 5; parâmetro de campo para trocar a métrica |
| **3. Lojas e Metas** | Quem está abaixo da meta? | Matriz de lojas com Receita, Meta, Atingimento e ícones; mapa de estados; comparativo entre lojas físicas e online |
| **4. Clientes** | Estamos ganhando clientes? | Clientes ativos, clientes novos, ticket médio por segmento, receita por segmento |
| **5. Detalhe do Produto** | Ficha de um produto (drillthrough) | Evolução mensal, melhores lojas, margem, desconto médio |
| **6. Sobre** | Como ler este relatório? | Fonte, definições das medidas, responsável, última atualização |

**Medidas novas deste projeto**, além das dos Módulos 5 e 6:

```
Desconto Médio % =
DIVIDE(
    SUMX(fVendas, fVendas[Quantidade] * fVendas[PrecoUnitario] * fVendas[Desconto]),
    SUMX(fVendas, fVendas[Quantidade] * fVendas[PrecoUnitario])
)

Clientes Novos =
VAR _Inicio = MIN(dCalendario[Data])
VAR _Fim = MAX(dCalendario[Data])
RETURN
    COUNTROWS(
        FILTER(
            dClientes,
            dClientes[DataCadastro] >= _Inicio && dClientes[DataCadastro] <= _Fim
        )
    )

Receita por Vendedor =
DIVIDE([Receita], DISTINCTCOUNT(fVendas[IdVendedor]))
```

O **desconto médio ponderado** divide o valor total dos descontos pelo valor total antes dos descontos. É mais correto do que a média simples dos percentuais, porque vendas grandes pesam mais.

**Critérios de avaliação (use como rúbrica, 100 pontos):**

| Critério | Pontos | O que olhar |
| --- | --- | --- |
| **Dados** | 20 | Tipos corretos, sem linhas duplicadas, consultas organizadas, parâmetro de caminho |
| **Modelo** | 20 | Estrela, calendário marcada, chaves ocultas, direção única, nomes claros |
| **DAX** | 20 | Medidas em tabela própria, variáveis, DIVIDE, formato e descrição; números conferidos |
| **Design** | 20 | Grade, cores com intenção, títulos que concluem, comparação em cada KPI, teste dos 5 segundos |
| **Interatividade e entrega** | 20 | Drill, drillthrough, marcadores, publicação, atualização, RLS, página Sobre |

### 12.2 Projeto 2: Dashboard Financeiro (semiguiado)

Aqui ela monta a base. O desafio é modelar dados que ela mesma estrutura. Peça que construa em Excel uma tabela de **lançamentos** com cerca de 300 linhas (pode ser fictícia ou baseada em dados reais anonimizados) com estas colunas:

| Coluna | Exemplo |
| --- | --- |
| Data | 15/03/2025 |
| IdConta | 4.1.02 |
| Cenário | Realizado ou Orçado |
| IdCentroCusto | CC03 |
| Valor | Positivo para receitas, negativo para despesas |

Mais as dimensões **dContas** (código, nome, grupo: Receita, Custos, Despesas Operacionais, Impostos) e **dCentrosCusto**. O desafio de modelagem: o orçado e o realizado ficam **na mesma tabela fato**, separados pela coluna Cenário, e ambas as medidas viram `CALCULATE` com filtro de cenário.

**Medidas principais:**

```
Realizado = CALCULATE(SUM(fLancamentos[Valor]), fLancamentos[Cenário] = "Realizado")
Orçado = CALCULATE(SUM(fLancamentos[Valor]), fLancamentos[Cenário] = "Orçado")
Desvio = [Realizado] - [Orçado]
Desvio % = DIVIDE([Desvio], ABS([Orçado]))

Saldo Acumulado =
CALCULATE(
    [Realizado],
    FILTER(ALL(dCalendario[Data]), dCalendario[Data] <= MAX(dCalendario[Data]))
)
```

O `ABS` no denominador evita um sinal invertido quando o valor orçado é negativo (despesas).

**Visuais obrigatórios:**

- **Cascata** da DRE: receita bruta, menos impostos, menos custos, menos despesas, igual ao resultado.
- **Orçado contra realizado** por mês, em colunas e linha.
- **Fluxo de caixa acumulado**, em linha, com a linha de zero destacada.
- **Matriz de desvio** por grupo de conta e centro de custo, com formatação condicional (desvio ruim em vermelho, com ícone).
- **Drillthrough** da matriz para a lista de lançamentos de uma conta.

Ponto de atenção didático: sinais. Em finanças, "desvio positivo" é bom para receita e ruim para despesa. Peça que ela decida e documente uma convenção de sinais na página Sobre, antes de formatar cores.

### 12.3 Projeto 3: Dashboard livre (autônomo)

Este é o que prova que ela aprendeu: um painel a partir de dados do **contexto real dela** (trabalho, estudo, casa), sem roteiro. Siga o processo profissional:

1. **Briefing** (as cinco perguntas do Módulo 8), por escrito.
2. **Levantamento das fontes** e de quem as mantém.
3. **Modelo no papel:** quais são as fatos, as dimensões e as chaves?
4. **Protótipo de página** desenhado à mão.
5. **Construção** em ordem: dados, modelo, medidas e visuais, na sequência dos módulos.
6. **Rodadas de feedback** com você no papel de cliente: três rodadas, cada uma com uma lista curta de ajustes.
7. **Publicação**, atualização agendada e documentação.

Ideias de tema, com os indicadores típicos de cada um:

| Tema | Indicadores típicos |
| --- | --- |
| **Recursos humanos** | Headcount, turnover, tempo médio de casa, absenteísmo, custo de pessoal |
| **Estoque e logística** | Giro, cobertura em dias, ruptura, entregas no prazo, custo por entrega |
| **Marketing** | Leads, custo por lead, conversão por etapa do funil, retorno por canal |
| **Projetos** | Tarefas por status, atraso, horas previstas contra realizadas, entregas por responsável |
| **Produção industrial** | Disponibilidade, desempenho, qualidade e **OEE** (eficiência global do equipamento) |
| **Finanças pessoais** | Receitas e despesas por categoria, saldo, orçado contra realizado, evolução patrimonial |

O **OEE**, por exemplo, é o produto de três fatores: `Disponibilidade × Desempenho × Qualidade`. Em DAX, cada fator vira uma medida com `DIVIDE`, e o OEE é a multiplicação das três. É um ótimo exemplo de **medida composta**: as partes são simples, e a combinação conta a história.

### 12.4 Checklist final de entrega

Antes de considerar qualquer projeto entregue:

- [ ] Todos os números-chave foram **conferidos** contra a fonte em pelo menos três recortes (total, por mês, por categoria).
- [ ] O relatório funciona com qualquer combinação de segmentações, sem ficar em branco ou quebrar.
- [ ] Todos os visuais têm título claro e formato de número correto.
- [ ] Passou no teste dos 5 segundos.
- [ ] A página **Sobre** tem fonte, definições, responsável e data de atualização.
- [ ] Atualização agendada funcionando e com alerta de falha ligado.
- [ ] Acesso definido por função ou aplicativo, e RLS testada se houver dados restritos.
- [ ] Layout do celular definido para os visuais principais.
- [ ] Arquivo `.pbix` salvo com nome padronizado e cópia de segurança.

### 12.5 Para continuar aprendendo

- **Prática deliberada:** escolher um dashboard bem feito (da comunidade ou de uma empresa), tentar reproduzi-lo e comparar. É o jeito mais rápido de melhorar.
- **Certificação:** o exame da Microsoft para analista de dados do Power BI (PL-300) cobre quase tudo deste curso e serve como meta de estudo, mesmo que ela não faça a prova. Confira o conteúdo atual do exame no site da Microsoft Learn.
- **Fontes confiáveis:** Microsoft Learn (trilhas gratuitas), o blog oficial do Power BI com as novidades mensais, a comunidade Fabric e o site SQLBI para DAX e modelagem.

## Apêndices

### A. Cheat sheet de DAX

Consulta rápida das funções mais usadas. A coluna da direita indica o módulo em que a função é explicada.

| Grupo | Função | Para quê | Módulo |
| --- | --- | --- | --- |
| **Agregação** | `SUM`, `AVERAGE`, `MIN`, `MAX` | Operar sobre uma coluna | 5 |
|  | `COUNT`, `COUNTROWS`, `DISTINCTCOUNT` | Contar valores, linhas e únicos | 5 |
| **Iteradores** | `SUMX`, `AVERAGEX`, `MAXX`, `MINX`, `COUNTX` | Calcular linha a linha e depois agregar | 5, 6 |
| **Lógicas** | `IF`, `SWITCH`, `AND`, `OR`, `IN` | Condições e faixas | 5 |
|  | `DIVIDE` | Divisão segura | 5 |
|  | `ISBLANK`, `COALESCE` | Tratar vazios | 5 |
| **Filtro** | `CALCULATE`, `CALCULATETABLE` | Mudar o contexto de filtro | 5 |
|  | `FILTER` | Filtrar por condição complexa | 6 |
|  | `ALL`, `REMOVEFILTERS` | Ignorar filtros | 5 |
|  | `ALLSELECTED`, `ALLEXCEPT` | Ignorar filtros parcialmente | 6 |
|  | `VALUES`, `DISTINCT` | Lista de valores no contexto | 6 |
|  | `SELECTEDVALUE`, `HASONEVALUE` | Ler a escolha do usuário | 5, 6 |
|  | `KEEPFILTERS`, `TREATAS`, `USERELATIONSHIP` | Combinar filtros, simular relações, ativar relação inativa | 6, 11 |
|  | `TOPN`, `RANKX` | Top N e ranking | 6 |
| **Tempo** | `TOTALYTD`, `DATESYTD` | Acumulado do ano | 6 |
|  | `SAMEPERIODLASTYEAR`, `DATEADD`, `PARALLELPERIOD` | Comparar com outro período | 6 |
|  | `DATESINPERIOD`, `DATESBETWEEN` | Janelas móveis e intervalos | 6 |
| **Relações** | `RELATED`, `RELATEDTABLE` | Buscar dado de outra tabela | 5 |
| **Tabelas** | `ADDCOLUMNS`, `SELECTCOLUMNS` | Criar e ajustar tabelas virtuais | 11 |
|  | `SUMMARIZE`, `SUMMARIZECOLUMNS` | Agrupar e resumir | 11 |
|  | `CALENDAR`, `DATATABLE` | Tabelas de datas e tabelas manuais | 4, 11 |
|  | `UNION`, `EXCEPT`, `INTERSECT`, `CROSSJOIN` | Operações entre tabelas | 11 |
| **Texto** | `FORMAT`, `CONCATENATEX` | Formatar e juntar textos | 6, 8 |
| **Segurança** | `USERPRINCIPALNAME` | E-mail do usuário, para RLS dinâmica | 10 |
| **Grupos de cálculo** | `SELECTEDMEASURE` | A medida atual dentro de um item | 11 |

### B. Problemas comuns e como resolver

| Sintoma | Causa mais provável | O que fazer |
| --- | --- | --- |
| Todas as linhas mostram o mesmo valor | Falta relacionamento entre a dimensão usada e a fato, ou ele está inativo | Exibição Modelo: criar ou ativar o relacionamento |
| Total geral diferente da soma das linhas | Medida de razão ou média, que não é aditiva | Comportamento correto; confirme que o cálculo no total faz sentido |
| Meses fora de ordem | Faltou **Classificar por coluna** | Ordenar Mês por MesNum |
| Inteligência de tempo vazia ou errada | Calendário não marcada, com buracos, ou função aplicada à data da fato | Marcar tabela de datas; usar dCalendario\[Data\] |
| "Uma tabela de vários valores foi fornecida onde era esperado um valor único" | Referenciar uma coluna em uma medida sem agregação | Usar `SELECTEDVALUE`, `MAX` ou outra agregação |
| Relacionamento recusado: valores duplicados | A chave do lado "1" não é única | Remover duplicatas no Power Query ou escolher outra chave |
| Relacionamento ficou tracejado (inativo) | Existe outro caminho ativo entre as mesmas tabelas | Eliminar o caminho duplo ou usar `USERELATIONSHIP` |
| Número de texto virou erro ao importar | Formato brasileiro lido com a localidade errada | Alterar tipo usando localidade Português (Brasil) |
| Acentos viram símbolos estranhos no CSV | Codificação errada | Trocar a origem do arquivo (UTF-8 ou 1252) |
| Atualização agendada falha | Credencial vencida, arquivo movido, gateway offline | Ver o histórico de atualização e corrigir credenciais ou caminho |
| Relatório lento | Visuais demais, medidas pesadas, colunas de alta cardinalidade | Analisador de Desempenho (Módulo 11) |
| Ninguém consegue abrir o relatório publicado | Falta de licença ou acesso ao espaço ou aplicativo | Verificar licença e função de cada pessoa |

### C. Glossário

| Termo | Significado |
| --- | --- |
| **Aplicativo (app)** | Pacote de relatórios publicado para o público final no Service |
| **Cardinalidade** | Quantas linhas de cada lado de um relacionamento (1:\*, *:*) |
| **Coluna calculada** | Coluna criada com DAX, calculada na atualização e guardada no modelo |
| **Conector** | Adaptador que liga o Power BI a um tipo de fonte de dados |
| **Contexto de filtro** | Conjunto de filtros que se aplica a uma célula do visual antes de calcular |
| **Contexto de linha** | Avaliação de uma expressão linha a linha, em colunas calculadas e iteradores |
| **DAX** | Linguagem de fórmulas do modelo (Data Analysis Expressions) |
| **Dimensão** | Tabela de descrições: produtos, clientes, datas |
| **DirectQuery** | Modo que consulta a fonte a cada clique, sem copiar os dados |
| **Drillthrough** | Navegação para uma página de detalhe filtrada pelo item clicado |
| **Esquema estrela** | Modelo com uma fato central ligada a várias dimensões |
| **ETL** | Extrair, transformar e carregar dados; no Power BI, o trabalho do Power Query |
| **Fato** | Tabela de eventos e números: vendas, lançamentos |
| **Gateway** | Ponte segura entre dados locais e o Service |
| **Medida** | Cálculo em DAX avaliado na hora, conforme os filtros |
| **Modelo semântico** | Tabelas, relacionamentos e medidas por trás de um relatório (antigo "conjunto de dados") |
| **M** | Linguagem do Power Query |
| **Query folding** | Tradução das etapas do Power Query para a linguagem da fonte, como SQL |
| **RLS** | Segurança em nível de linha: cada pessoa vê só as linhas permitidas |
| **Segmentação de dados** | Filtro visual que o leitor opera com cliques |
| **Espaço de trabalho** | Pasta de equipe no Service, que agrupa relatórios e modelos |
| **Transição de contexto** | Conversão do contexto de linha em contexto de filtro ao chamar uma medida |

### D. Para quem ensina

**Roteiro de uma aula de 90 minutos:**

| Tempo | Etapa | O que fazer |
| --- | --- | --- |
| 10 min | Revisão | Ela explica em voz alta o que fez na aula anterior, sem olhar |
| 15 min | Conceito novo | Você mostra na tela, narrando os porquês |
| 40 min | Mão na massa | Ela faz o exercício do módulo. Você só pergunta, não clica no teclado dela |
| 15 min | Desafio | Uma variação do exercício, sem dicas |
| 10 min | Fechamento | Ela resume em três frases o que aprendeu e o que ainda confunde |

**Perguntas que ensinam mais do que respostas:**

- "O que você espera que apareça antes de eu clicar?"
- "Por que esse número mudou quando você escolheu o ano?"
- "Como você conferiria se esse total está certo?"
- "Se o dado novo chegasse amanhã, o que quebraria?"

**Quando ela travar:** peça que simplifique. Uma tabela simples, uma medida, um filtro. Quase todo problema difícil é um problema simples com três coisas misturadas.

**Trilha de entregáveis** (um arquivo salvo por módulo):

- [ ] Módulo 1: `Modulo01_PrimeiroRelatorio.pbix`
- [ ] Módulo 2: `Modulo02_Importacao.pbix`
- [ ] Módulo 3: `Modulo03_PowerQuery.pbix`
- [ ] Módulo 4: `Modulo04_Modelo.pbix`
- [ ] Módulo 5: `Modulo05_DAX.pbix`
- [ ] Módulo 6: `Modulo06_DAX_Intermediario.pbix`
- [ ] Módulo 7: `Modulo07_Visuais.pbix`
- [ ] Módulo 8: `Modulo08_Design.pbix`
- [ ] Módulo 9: `Modulo09_Interatividade.pbix`
- [ ] Módulo 10: `Modulo10_Publicado.pbix`
- [ ] Módulo 11: `Modulo11_Avancado.pbix`
- [ ] Módulo 12: três projetos finais entregues

### E. Fontes consultadas

- [SQLBI: separadores DAX padrão no Power BI Desktop](https://sqlbi.com/blog/marco/2020/05/20/standard-dax-separators-in-power-bi-desktop): vírgula e ponto como padrão desde maio de 2020.
- [Microsoft: Deprecating Power BI Q&A](https://powerbi.microsoft.com/blog/deprecating-power-bi-qa): descontinuação do Q&A em dezembro de 2026, com Copilot como substituto.
- [Blog do Power BI](https://powerbi.microsoft.com/pt-br/blog/author/ruiromano): PBIR como formato padrão desde janeiro de 2026 e exibição TMDL disponível no Desktop.
- [Microsoft Learn: novidades do Power BI](https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new): página mensal de novidades, atualizada em 17/11/2026 quando consultada.

O Power BI recebe atualização todo mês. Nomes de botões, recursos em pré-visualização e regras de licenciamento podem mudar depois de novembro de 2026. Na dúvida, confira a documentação oficial da versão instalada.
