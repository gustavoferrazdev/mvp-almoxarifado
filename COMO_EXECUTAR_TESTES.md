# Como executar os testes do MVP

## Requisitos
- Python 3 instalado
- Terminal (PowerShell, Prompt de Comando ou terminal do VS Code)

## Preparar o ambiente
Na pasta do projeto, execute:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Se o PowerShell bloquear a ativação do ambiente, use diretamente:
```powershell
python -m pip install -r requirements.txt
```

## Executar os testes unitários
```powershell
python -m unittest discover -s tests -v
```

O resultado esperado é a indicação de 14 testes executados e `OK`.

## Medir a cobertura
```powershell
python -m coverage run --source=app -m unittest discover -s tests
python -m coverage report -m
```

O relatório esperado para a versão atual do projeto é 100% de cobertura de `app.py`.

## Escopo
O MVP implementa operações básicas em memória: cadastro de itens, entrada, saída com bloqueio de saldo insuficiente e consulta de estoque. Os testes são unitários; ainda não existe integração com banco de dados ou interface gráfica.
