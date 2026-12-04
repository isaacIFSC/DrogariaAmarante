from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(r"C:\Users\isaac\OneDrive\Documentos\Projetos\DrogariaAmarante")
SOURCE = Path(r"C:\Users\isaac\Downloads\Documento_DrogariaAmarante.docx")
OUTPUT = ROOT / "docs" / "manual_atualizado" / "Documento_DrogariaAmarante_atualizado.docx"
FIGURES = ROOT / "docs" / "manual_atualizado"


def set_run(run, size=12, bold=False, italic=False):
    run.font.name = "Arial"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)
    return run


def add_paragraph(doc, text="", *, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=6, before=0, size=12, bold=False, keep=False):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_together = True
    p.paragraph_format.keep_with_next = keep
    if text:
        set_run(p.add_run(text), size=size, bold=bold)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(12 if level == 1 else 6)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    set_run(p.add_run(text), size=12, bold=True)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_together = True
    p.paragraph_format.left_indent = Cm(0.65)
    p.paragraph_format.first_line_indent = Cm(-0.45)
    set_run(p.add_run("– " + text), size=12)
    return p


def add_number(doc, text):
    p = doc.add_paragraph(style="List Number")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_together = True
    set_run(p.add_run(text), size=12)
    return p


def add_figure(doc, filename, caption, width_cm=15.0):
    path = FIGURES / filename
    if not path.exists():
        raise FileNotFoundError(path)
    image_p = doc.add_paragraph()
    image_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    image_p.paragraph_format.space_before = Pt(4)
    image_p.paragraph_format.space_after = Pt(2)
    image_p.paragraph_format.keep_together = True
    image_p.add_run().add_picture(str(path), width=Cm(width_cm))

    caption_p = doc.add_paragraph()
    caption_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_p.paragraph_format.line_spacing = 1.0
    caption_p.paragraph_format.space_before = Pt(2)
    caption_p.paragraph_format.space_after = Pt(0)
    caption_p.paragraph_format.keep_with_next = True
    set_run(caption_p.add_run(caption), size=10)

    source_p = doc.add_paragraph()
    source_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    source_p.paragraph_format.line_spacing = 1.0
    source_p.paragraph_format.space_after = Pt(8)
    set_run(source_p.add_run("Fonte: captura de tela da plataforma Drogaria Amarante (2026)."), size=10)


def add_hyperlink(paragraph, label, url):
    rel_id = paragraph.part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), rel_id)
    run = OxmlElement("w:r")
    props = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), "Arial")
    fonts.set(qn("w:hAnsi"), "Arial")
    props.append(fonts)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "000000")
    props.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    props.append(underline)
    size = OxmlElement("w:sz")
    size.set(qn("w:val"), "24")
    props.append(size)
    run.append(props)
    text = OxmlElement("w:t")
    text.text = label
    run.append(text)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_page_number(section):
    section.header.is_linked_to_previous = False
    p = section.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    run = OxmlElement("w:r")
    props = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), "Arial")
    fonts.set(qn("w:hAnsi"), "Arial")
    props.append(fonts)
    size = OxmlElement("w:sz")
    size.set(qn("w:val"), "20")
    props.append(size)
    run.append(props)
    value = OxmlElement("w:t")
    value.text = "1"
    run.append(value)
    field.append(run)
    p._p.append(field)
    section.header_distance = Cm(1.5)


def main():
    doc = Document(str(SOURCE))

    marker = next(
        (p for p in doc.paragraphs if p.text.strip().lower() == "manual de uso do sistema"),
        None,
    )
    if marker is None:
        raise RuntimeError("Não encontrei a seção original 'Manual de uso do sistema'.")

    body = doc._element.body
    children = list(body)
    marker_index = children.index(marker._p)
    for child in children[marker_index:]:
        if child.tag != qn("w:sectPr"):
            body.remove(child)

    section = doc.add_section(WD_SECTION.NEW_PAGE)
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(3)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.footer_distance = Cm(1.5)
    add_page_number(section)

    title = add_paragraph(doc, "APÊNDICE A – MANUAL DO USUÁRIO DA PLATAFORMA", align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=8, size=12, bold=True, keep=True)
    title.paragraph_format.keep_with_next = True
    add_paragraph(doc, "Drogaria Amarante", align=WD_ALIGN_PARAGRAPH.CENTER, after=2, size=12, bold=True, keep=True)
    add_paragraph(doc, "Versão atualizada em 3 de dezembro de 2026", align=WD_ALIGN_PARAGRAPH.CENTER, after=12, size=10)

    add_paragraph(doc, "Este manual apresenta os fluxos que estão disponíveis na versão atual da plataforma Drogaria Amarante. Ele orienta o acesso do cliente, a consulta ao catálogo, o uso do carrinho e do checkout, além das tarefas de administração de produtos e pedidos.")

    add_heading(doc, "1. Acesso à plataforma")
    add_paragraph(doc, "Para executar o sistema localmente, inicie o Docker Desktop e o Docker Compose. Na pasta raiz do repositório, execute:")
    p = add_paragraph(doc, "docker compose -f .\\drugstoreAmarante\\docker-compose.yml up --build", align=WD_ALIGN_PARAGRAPH.LEFT, after=6)
    for run in p.runs:
        set_run(run, size=10)
    add_paragraph(doc, "Se o terminal já estiver na pasta drugstoreAmarante, execute docker compose up --build. Mantenha o terminal aberto enquanto utiliza a aplicação. Depois, abra http://localhost:8080 no navegador.")
    add_paragraph(doc, "O código-fonte e os documentos do projeto estão no repositório público da equipe: ", align=WD_ALIGN_PARAGRAPH.LEFT, after=6)
    add_hyperlink(doc.paragraphs[-1], "DrogariaAmarante no GitHub", "https://github.com/isaacIFSC/DrogariaAmarante")

    add_heading(doc, "2. Página inicial e catálogo")
    add_paragraph(doc, "A página inicial reúne o banner, o campo de busca, os atalhos de navegação e os produtos disponíveis. O menu superior permite voltar ao catálogo, abrir filtros, acessar a conta e consultar o carrinho.")
    add_figure(doc, "01-home-cliente.png", "Figura 1 – Página inicial da plataforma.", 15.0)

    add_heading(doc, "2.1. Busca, filtros e ordenação", level=2)
    add_paragraph(doc, "Use o campo de busca para localizar produtos pelo nome ou marca. Em Filtros Avançados, selecione uma categoria ou marca, informe faixas de preço e escolha se deseja ver todos os produtos, somente os disponíveis ou os indisponíveis. Clique em Aplicar Filtros. Para ordenar a lista, use o menu Ordenar por; para remover os critérios, clique em Limpar Filtros.")
    add_figure(doc, "11-filtros-catalogo.png", "Figura 2 – Filtros e opções de ordenação do catálogo.", 15.0)

    add_heading(doc, "2.2. Detalhes do produto", level=2)
    add_paragraph(doc, "Clique no nome ou em Ver Detalhes para abrir a página do produto. Ela apresenta categoria, marca, descrição, preço unitário, estoque e disponibilidade. Quando houver estoque, escolha a quantidade e clique em Adicionar ao Carrinho.")
    add_figure(doc, "02-produto.png", "Figura 3 – Detalhes de um produto.", 14.0)

    add_heading(doc, "3. Cadastro, login e perfil")
    add_paragraph(doc, "O acesso de clientes é separado do painel administrativo. Para criar uma conta, abra /cadastro e preencha nome, sobrenome, e-mail, senha, CPF, telefone, gênero e data de nascimento. Depois, clique em Cadastrar. Para entrar, abra /login, informe e-mail ou CPF e senha e clique em Entrar.")
    add_figure(doc, "09-cadastro-cliente.png", "Figura 4 – Cadastro de cliente.", 15.0)
    add_figure(doc, "10-login-cliente.png", "Figura 5 – Login do cliente.", 15.0)
    add_paragraph(doc, "Após entrar, o menu mostra Meu Perfil. Nessa área o cliente consulta os dados da conta e os pedidos recentes, incluindo código de rastreio, status, forma de pagamento, total e endereço informado. Use Sair para encerrar a sessão.")

    add_heading(doc, "4. Carrinho de compras")
    add_paragraph(doc, "Ao adicionar um produto, a plataforma confirma a inclusão no carrinho. Na página /carrinho, revise os itens e seus preços, ajuste a quantidade pelos botões de mais e menos ou remova um item. O resumo apresenta subtotal, descontos, taxa de entrega e total. Clique em Prosseguir para Checkout para continuar.")
    add_figure(doc, "03-carrinho.png", "Figura 6 – Carrinho com item, quantidades e resumo do pedido.", 15.0)

    add_heading(doc, "5. Checkout e pagamento")
    add_paragraph(doc, "No checkout, confirme os dados pessoais e informe o endereço de entrega solicitado. A tela oferece opções de pagamento como cartão de crédito, Pix e débito online. Na versão atual, essas opções registram apenas a preferência: a integração com provedores de pagamento ainda não está ativa. Ao clicar em Registrar pedido pendente, o sistema cria um pedido com status Aguardando Pagamento; nenhuma cobrança é realizada. Não informe dados reais de cartão.")
    add_figure(doc, "04-checkout.png", "Figura 7 – Checkout e resumo da compra.", 12.0)

    add_heading(doc, "6. Área administrativa")
    add_paragraph(doc, "A equipe administrativa acessa /admin/login com credenciais fornecidas pelo responsável do projeto. Não inclua senhas neste documento. Após o login, o dashboard resume produtos, clientes e administradores cadastrados e oferece atalhos para produtos e pedidos.")
    add_figure(doc, "12-login-admin.png", "Figura 8 – Acesso administrativo.", 14.5)
    add_figure(doc, "05-dashboard-admin.png", "Figura 9 – Dashboard administrativo.", 14.0)

    add_heading(doc, "6.1. Cadastro manual e importação de produtos", level=2)
    add_paragraph(doc, "Em Produtos, o formulário Cadastro manual permite incluir um item preenchendo nome, marca, categoria, preço, estoque e descrição. A URL da imagem é opcional. Clique em Salvar produto para gravar o item.")
    add_figure(doc, "06-admin-produtos.png", "Figura 10 – Cadastro manual de produtos e acesso à importação.", 13.5)
    add_paragraph(doc, "Para cadastrar vários itens, abra Importar CSV, selecione o arquivo e clique em Importar arquivo. A importação aceita o relatório de estoque separado por ponto e vírgula, com o cabeçalho codigo;descricao;ncm;icms;unidade;qtd;vlrUnit;vlrTotal. Aguarde a mensagem de retorno antes de sair da página.")
    add_figure(doc, "07-importar-csv.png", "Figura 11 – Formato esperado para importação por CSV.", 14.5)

    add_heading(doc, "6.2. Acompanhamento e atualização de pedidos", level=2)
    add_paragraph(doc, "Em Pedidos, use o filtro para selecionar um status. Cada pedido pode ser aberto para consulta dos itens, dados de contato, entrega e pagamento. Para atualizar o andamento, escolha o novo status no campo Atualizar status e clique em Salvar status. Os status disponíveis são Aguardando Pagamento, Pagamento Confirmado, Em Separação, Enviado, Entregue e Cancelado.")
    add_figure(doc, "08-admin-pedidos.png", "Figura 12 – Gestão de pedidos com filtro aplicado.", 14.5)

    add_heading(doc, "7. Observações sobre a versão atual")
    add_bullet(doc, "O ambiente demonstrado é local e depende de Docker Compose, da aplicação e do banco de dados configurados no projeto.")
    add_bullet(doc, "O checkout registra pedidos pendentes; pagamento eletrônico e confirmação bancária ainda não estão integrados.")
    add_bullet(doc, "O dashboard exibe um resumo operacional. A área de relatórios está indicada como recurso futuro.")
    add_bullet(doc, "Os dados exibidos dependem do catálogo e dos pedidos presentes no banco de dados do ambiente em execução.")

    add_heading(doc, "Referências")
    ref = add_paragraph(doc, "INSTITUTO FEDERAL DE SANTA CATARINA. Sistema de Bibliotecas Integradas. Manual de normalização de trabalhos acadêmicos. Florianópolis: IFSC, 2025. Disponível em: ", align=WD_ALIGN_PARAGRAPH.LEFT, after=4, size=10)
    add_hyperlink(ref, "Manual de normalização do IFSC", "https://www.ifsc.edu.br/documents/d/documentos-uteis/manual-de-normalizacao_rev_08abr25-pdf")
    set_run(ref.add_run(". Acesso em: 3 dez. 2026."), size=10)

    doc.core_properties.title = "Manual do Usuário da Plataforma Drogaria Amarante"
    doc.core_properties.subject = "Apêndice atualizado da documentação do projeto"
    doc.core_properties.author = "Isaac Carvalho da Mota; Gabriela Adara Amarante"
    doc.core_properties.keywords = "Drogaria Amarante, IFSC, manual do usuário, e-commerce"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUTPUT))
    print(OUTPUT)


if __name__ == "__main__":
    main()
