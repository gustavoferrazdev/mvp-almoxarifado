# Autenticação e segurança

Este documento registra diretrizes de segurança adequadas ao escopo de um MVP de controle de almoxarifado. São requisitos e recomendações de projeto, não controles já implementados.

## Acesso
- Restringir o acesso às pessoas autorizadas.
- Identificar o usuário responsável pelas movimentações.
- Prever encerramento de sessão após o uso, conforme os recursos da tecnologia escolhida.

## Proteção de dados
- Solicitar apenas os dados necessários ao funcionamento do MVP.
- Validar os dados informados antes de registrar uma movimentação.
- Impedir quantidades inválidas e saídas superiores ao saldo disponível.
- Não armazenar senhas em texto puro; utilizar mecanismo apropriado de hash de senha caso exista autenticação por senha.

## Autorização e rastreabilidade
As operações de cadastro e movimentação devem ser disponibilizadas conforme o perfil de acesso definido para o projeto. O histórico deve permitir identificar quem realizou cada registro.

## Limitação
A escolha e a configuração dos mecanismos concretos dependem da tecnologia adotada e de sua implementação.
