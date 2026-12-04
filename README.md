# Drogaria Amarante

Projeto acadêmico desenvolvido no Instituto Federal de Santa Catarina (IFSC), Câmpus Gaspar. A aplicação oferece catálogo de produtos, carrinho, registro de pedidos e painel administrativo.

**Feito por Isaac Carvalho da Mota e Gabriela Adara Amarante.**

## Requisitos

- Docker Desktop com Docker Compose
- Git LFS, caso queira baixar os vídeos de demonstração

## Executar

No PowerShell, configure os dados do administrador inicial e suba os serviços:

```powershell
$env:DROGARIA_ADMIN_EMAIL = 'admin@exemplo.com'
$env:DROGARIA_ADMIN_PASSWORD = 'defina-uma-senha'
$env:DROGARIA_ADMIN_CPF = 'cpf-sem-pontuacao'
$env:DROGARIA_ADMIN_PHONE = 'telefone'
docker compose -f drugstoreAmarante/docker-compose.yml up --build
```

O administrador inicial só é criado quando as quatro variáveis estão definidas. Para encerrar os serviços, use `Ctrl+C` e execute:

```powershell
docker compose -f drugstoreAmarante/docker-compose.yml down
```

## Acessar e usar

- Aplicação: [http://localhost:8080](http://localhost:8080)
- Clientes: crie uma conta em `/cadastro` e entre em `/login`.
- Administração: entre em `/admin/login` com as credenciais definidas nas variáveis `DROGARIA_ADMIN_*`.
- Banco SQL Server: `localhost:1433`.

O checkout registra pedidos como aguardando pagamento; a cobrança não está integrada.

## Manual e apresentação

- [Manual do usuário](docs/manual_atualizado/Documento_DrogariaAmarante_atualizado.docx)
- [Apresentação HTML](apresentacao_final.html)
- Os vídeos da apresentação ficam em `videos/`. Para baixá-los após clonar o repositório, instale Git LFS e execute `git lfs pull`.
