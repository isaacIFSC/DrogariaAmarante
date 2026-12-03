# Roadmap de desenvolvimento

## Estado atual (12/11/2026)

O projeto ja tem catalogo, carrinho, cadastro/login por sessao, checkout, historico e painel inicial. A prioridade agora e fechar e demonstrar um fluxo vertical confiavel, em vez de iniciar todas as funcionalidades descritas no escopo original.

## Plano de acao para apresentacao na faculdade

### Etapa 1 — Fechar regras de pedido e estoque (prioridade imediata)
- [x] Validar disponibilidade no servidor e reservar/descontar estoque na transacao de criacao do pedido.
- [x] Bloquear produtos durante a validacao para impedir que compras concorrentes ultrapassem o saldo.
- [x] Devolver estoque uma unica vez quando pedido elegivel for cancelado.
- [x] Restringir transicoes de status a uma sequencia coerente.
- [ ] Criar testes automatizados para falta de estoque, compra concorrente, cancelamento e transicao invalida.
- [ ] Definir expiracao de pedidos pendentes para liberar reservas abandonadas.

### Etapa 2 — Validar a demonstracao ponta a ponta
- [ ] Preparar dados ficticios reproduziveis e credencial administrativa local documentada.
- [ ] Demonstrar cadastro/login, catalogo, carrinho, compra sem estoque suficiente, compra bem-sucedida e consulta do pedido.
- [ ] Demonstrar no painel a progressao do pedido e o cancelamento com reposicao do saldo.
- [ ] Confirmar que valores, frete e total exibidos correspondem ao resumo calculado no servidor.

### Etapa 3 — Consolidar qualidade e material academico
- [ ] Rodar build e testes automatizados em banco limpo e registrar resultado.
- [ ] Atualizar manual do usuario e capturas de tela da versao final.
- [ ] Preparar apresentacao: problema, objetivos, arquitetura, regras de negocio, demonstracao, limitacoes e evolucoes.
- [ ] Revisar diferencas entre requisitos prometidos no README e funcionalidades realmente demonstraveis.

### Etapa 4 — Evolucao apos a apresentacao (fora do caminho critico)
- [ ] Integrar provedor real de pagamento com confirmacao assinada e idempotente.
- [ ] Expirar reserva automaticamente e registrar movimentos/auditoria de estoque.
- [ ] Completar CRUD e relatorios administrativos, frete real, notificacoes, LGPD e recuperacao de senha.

## Fases anteriores (referencia historica)
### Fase 1 - Base funcional do e-commerce
Objetivo: deixar o projeto minimamente navegavel para clientes.

- Implementar listagem completa de produtos.
- Implementar busca e filtros.
- Criar pagina de detalhe do produto.
- Criar carrinho com adicionar, remover e alterar quantidade.
- Exibir totais do carrinho.

## Fase 2 - Conta do cliente
Objetivo: permitir identificacao e historico.

- Cadastro de usuario.
- Login e logout.
- Hash de senha seguro.
- Perfil do cliente.
- Historico de pedidos.

## Fase 3 - Checkout e pedidos
Objetivo: transformar carrinho em compra real.

- Criar entidade Pedido.
- Criar itens do pedido.
- Definir status de compra.
- Criar fluxo de checkout.
- Reservar e baixar estoque.

## Fase 4 - Pagamentos e integracoes
Objetivo: aproximar o projeto de uma operacao real.

- Integrar Pix.
- Integrar cartao.
- Integrar debito.
- Registrar confirmacao de pagamento.
- Preparar suporte a boleto, se necessario.

## Fase 5 - Administracao
Objetivo: permitir gestao interna.

- CRUD de produtos.
- CRUD de categorias e marcas.
- Gestao de estoque.
- Gestao de pedidos.
- Gestao de cupons e promocoes.

## Fase 6 - Inteligencia operacional
Objetivo: apoiar decisao e crescimento.

- Relatorios de vendas.
- Relatorios de estoque.
- Produtos mais vendidos.
- Clientes ativos.
- Painel resumido.

## Fase 7 - Qualidade e producao
Objetivo: preparar para evolucao sustentavel.

- Testes automatizados.
- Tratamento centralizado de erros.
- Logs e auditoria.
- CI/CD.
- Documentacao tecnica e de uso.

## Ordem recomendada de execucao imediata
1. Catalogo com busca e filtros.
2. Carrinho com escrita.
3. Cadastro e login.
4. Pedido e checkout.
5. Admin e estoque.
