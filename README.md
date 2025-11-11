# Pipeline Weekly Report

Script Python para limpeza e processamento de dados de tarefas exportadas do sistema de gestão de projetos.

## Funcionalidades

- Remove colunas desnecessárias do relatório
- Preenche valores vazios usando forward fill
- Agrupa dados por ID externo
- Gera relatório limpo em formato Excel

## Requisitos

```bash
pip install pandas openpyxl
```

## Como usar

1. Coloque o arquivo de entrada em `inputs/Tarefa (project.task).xlsx`
2. Execute o script:
   ```bash
   python cleanner.py
   ```
3. O arquivo limpo será salvo em `reports/Tarefa_clean.xlsx`

## Estrutura

```
Pipeline_Weekly_Report/
├── cleanner.py          # Script principal
├── inputs/              # Arquivos de entrada
└── reports/             # Relatórios gerados
```
