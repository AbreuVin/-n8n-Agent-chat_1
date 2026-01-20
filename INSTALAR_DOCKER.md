# 🐳 Instalação Docker Desktop - Windows

## ⚠️ IMPORTANTE - Pré-requisitos

Seu Windows deve atender a estes requisitos:

### **Windows 11 Pro/Enterprise/Education**
- **WSL 2** (Windows Subsystem for Linux 2)
- **Virtualização habilitada** no BIOS

### **Windows 10 Pro/Enterprise**
- **Build 19041 ou superior**
- **WSL 2** instalado
- **Virtualização habilitada** no BIOS

---

## 📥 Passo 1: Baixar Docker Desktop

1. Acesse: https://www.docker.com/products/docker-desktop
2. Clique em **"Download for Windows"**
3. Salve o arquivo `Docker Desktop Installer.exe`

---

## 🔧 Passo 2: Instalar WSL 2 (se necessário)

Abra **PowerShell como Administrador** e execute:

```powershell
# Ativar WSL 2
wsl --install

# Se já tem WSL instalado, atualize:
wsl --update
```

**Isso pode levar 5-10 minutos e pode pedir reinicialização.**

---

## 💾 Passo 3: Instalar Docker Desktop

1. **Execute o instalador** `Docker Desktop Installer.exe`
2. Quando perguntado, **deixe marcado**:
   - ✅ "Install required Windows components for WSL 2"
   - ✅ "Add Docker Compose"
3. **Clique em Install**
4. **Digite sua senha de Admin** quando pedido
5. **Aguarde a instalação** (~5-10 minutos)
6. **Clique em Close** quando terminar

---

## ✅ Passo 4: Reiniciar e Verificar

```powershell
# 1. Reinicie o computador (importante!)
Restart-Computer

# 2. Abra um novo PowerShell (não como admin)
# 3. Execute:
docker --version
docker ps
```

Se vir algo como:
```
Docker version 27.0.3, build ...
```

✅ **Docker está instalado corretamente!**

---

## 🚀 Passo 5: Iniciar o N8N

Depois de confirmar Docker:

```powershell
cd "C:\Users\Vinícius Abreu\OneDrive\Documentos\n8n Projects\-n8n-Agent-chat_1"
docker compose up -d
```

---

## ⚡ Troubleshooting

### ❌ "WSL 2 installation is incomplete"
```powershell
# Reinstale WSL 2:
wsl --unregister Docker-Desktop
wsl --install -d Ubuntu
```

### ❌ "Virtualização desabilitada"
Você precisa ativar no BIOS:
1. **Reinicie o PC** → Pressione `Del`, `F2`, `F10` ou `F12` (varia por fabricante)
2. Procure por: "Virtualization", "VT-x", "AMD-V" ou "SVM"
3. **Ative** e salve as mudanças

### ❌ "Docker Desktop não inicia"
```powershell
# Resete Docker:
& "C:\Program Files\Docker\Docker\Docker.exe" --reset
```

---

## 📊 Verificar Sistema

Se tiver dúvidas, execute:

```powershell
# Verificar WSL:
wsl --version

# Verificar virtualização (PowerShell Admin):
Get-WindowsOptionalFeature -Online | Where-Object {$_.FeatureName -like "*Hyper*"} | Select FeatureName, State
```

Ambos devem retornar **"Enabled"** ou versão ativa.

---

**Depois de instalar e reiniciar, me avise que continuamos!** 🚀
