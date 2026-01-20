# External Mode para Python em N8N

## O que é External Mode?

**External Mode** significa que N8N executa Python em um **processo externo** em vez de no processo principal. Isso é:
- ✅ Mais estável para produção
- ✅ Melhor isolamento de recursos
- ✅ Suporta timeouts customizáveis

## Sua Configuração Atual

O Python já está instalado no Docker e pronto para usar:

```dockerfile
FROM python:3.11-alpine
RUN pip install pandas numpy requests scipy
```

## Como Usar Python em Workflows

### 1. Abra um Workflow
- Acesse http://localhost:5678
- Crie um novo workflow ou abra um existente

### 2. Adicione um Node "Execute Python"
- Clique no ➕ para adicionar um nó
- Procure por **"Execute Python"** ou **"Python"**
- Clique para adicionar

### 3. Escreva Seu Código

```python
import pandas as pd

# Receber dados do node anterior
data = $input.all()

# Processar com pandas
df = pd.DataFrame(data)
result = df.sum().to_dict()

return [result]
```

## Configurações Avançadas

Se quiser customizar o comportamento do Python, edite o `docker-compose.yml`:

```yaml
environment:
  - N8N_PYTHON_BINARY_PATH=/usr/local/bin/python
  # Adicione outras variáveis conforme necessário
```

## Instalar Pacotes Adicionais

Se precisar de mais pacotes Python, edite o `Dockerfile`:

```dockerfile
RUN pip install --no-cache-dir pandas numpy requests scipy \
    matplotlib seaborn scikit-learn
```

Depois reconstrua:
```powershell
docker compose down
docker compose build --no-cache
docker compose up -d
```

## Troubleshooting

### Erro: "Module not found"
- Verifique se o pacote está instalado no Dockerfile
- Reconstrua a imagem: `docker compose build --no-cache`

### Erro: "Python timeout"
- Aumente o timeout em docker-compose.yml
- Otimize seu código Python (evite loops infinitos)

## Recursos

- **N8N Python Node Docs**: https://docs.n8n.io/nodes/n8n-nodes-base.python/
- **Task Runners (Enterprise)**: https://docs.n8n.io/hosting/configuration/task-runners/
- **Pandas Documentation**: https://pandas.pydata.org/docs/
