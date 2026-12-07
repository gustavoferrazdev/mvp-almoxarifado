# Modelagem conceitual

A modelagem abaixo identifica os principais grupos de informação previstos para o MVP. Trata-se de uma proposta conceitual, não de um banco de dados já implementado.

## Entidades propostas

### Materiais
Representa os itens controlados pelo almoxarifado, incluindo sua identificação e quantidade disponível.

### Movimentações
Registra operações de entrada e saída de materiais, permitindo acompanhar alterações no estoque.

### Fornecedores
Representa informações de fornecedores relacionadas à origem dos materiais, sem automatizar compras ou pedidos no escopo do MVP.

### Usuários
Identifica as pessoas autorizadas a acessar o sistema e permite associar um responsável a cada movimentação.

## Relações conceituais
- Um material pode estar associado a várias movimentações.
- Cada movimentação deve identificar o material e o tipo de operação.
- Uma movimentação deve permitir identificar o usuário responsável.
- Um fornecedor pode estar relacionado a materiais fornecidos.

## Observação
A estrutura definitiva, os atributos e os relacionamentos físicos dependem da etapa de implementação e validação técnica.
