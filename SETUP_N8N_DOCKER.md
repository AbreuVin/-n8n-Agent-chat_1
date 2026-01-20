# Setup N8N com Docker - Guia Completo ✅

## Pré-requisitos

### 1. **Docker Desktop** (Obrigatório)
- Baixe em: https://www.docker.com/products/docker-desktop
- Instale e reinicie o Windows
- Verifique a instalação:
  ```powershell
  docker --version
  docker compose version
  ```

### 2. **Verificar se Docker está rodando**
```powershell
docker ps
```

---

## Passos para Iniciar o N8N

### 1. **Abra o PowerShell**
Navegue até o diretório do projeto:
```powershell
cd "C:\Users\Vinícius Abreu\OneDrive\Documentos\n8n Projects\-n8n-Agent-chat_1"
```

### 2. **Inicie os containers**
```powershell
docker compose up -d
```

**Opções úteis:**
- `-d` = rodar em background (detached mode)
- `docker compose up` = rodar no foreground (ver logs em tempo real)

### 3. **Aguarde a inicialização** (30-60 segundos)
Verifique se está rodando:
```powershell
docker compose ps
```

---

## Acessar o N8N

### Via Navegador:
**URL**: http://localhost:5678

**Credenciais padrão:**
- **Usuário**: admin
- **Senha**: password

⚠️ **Importante**: Altere a senha na primeira vez após login!

---

## Comandos Úteis

### Ver logs em tempo real
```powershell
docker compose logs -f n8n
```

### Parar o N8N
```powershell
docker compose stop
```

### Reiniciar o N8N
```powershell
docker compose restart
```

### Remover containers (cuidado!)
```powershell
docker compose down
```

### Ver status dos containers
```powershell
docker compose ps
```

---

## Estrutura de Dados

- **Banco de dados**: SQLite (armazenado em `n8n_data`)
- **Workflows**: Salvos em `./workflows` e `/home/node/.n8n/workflows`
- **Persistência**: Os dados serão mantidos mesmo se parar o container

---

## Troubleshooting

### ❌ Porta 5678 já está em uso
```powershell
# Para encontrar o processo:
netstat -ano | findstr :5678

# Ou mude a porta no docker-compose.yml:
# Altere "5678:5678" para "5679:5678"
```

### ❌ Docker não inicia
- Verifique se Docker Desktop está rodando
- Reinicie o Docker Desktop
- Verifique recursos de sistema (RAM/CPU)

### ❌ Perda de conexão com container
```powershell
docker compose restart n8n
```

### ❌ Quer resetar tudo (limpar dados)
```powershell
docker compose down -v
docker compose up -d
```

---

## Próximos Passos

1. ✅ Acesse http://localhost:5678
2. ✅ Altere a senha padrão
3. ✅ Importe seu workflow (`My workflow.json`)
4. ✅ Configure suas credenciais/integrações

---

**Status**: Pronto para usar! 🚀
