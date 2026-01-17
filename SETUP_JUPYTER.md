# Setup Jupyter - Concluído ✅

## Status: Python e Jupyter Instalados com Sucesso!

### Ambiente Virtual Criado
- **Localização**: `C:\Users\vinok\OneDrive\Desktop\n8n Projects\1° Project\venv`
- **Python**: 3.13.9
- **Status**: Ativo e funcional

### Pacotes Instalados
- `jupyter` - Jupyter Notebook
- `ipykernel` - Kernel Python para Jupyter
- `notebook` - Interface de notebook
- `jupyterlab` - JupyterLab

### Como Usar

#### 1. **Ativar o Ambiente Virtual**
```powershell
.\venv\Scripts\Activate.ps1
```

#### 2. **Kernel do Jupyter**
O kernel "venv" foi registrado automaticamente e está disponível.

**Kernels disponíveis:**
- `venv` - Python 3.13.9 (seu ambiente virtual)

#### 3. **Abrir Jupyter Notebook**
```powershell
# Certifique-se de que o venv está ativado primeiro
jupyter notebook
```

#### 4. **No VS Code**
Quando criar um novo notebook:
1. Abra ou crie um arquivo `.ipynb`
2. Clique no seletor de kernel no canto superior direito
3. Escolha "Python (venv)"
4. Pronto! O notebook funcionará normalmente

### Troubleshooting

**Se o kernel não aparecer em VS Code:**
1. Abra a Paleta de Comandos (Ctrl+Shift+P)
2. Digite: `Python: Select Interpreter`
3. Escolha o Python do venv: `.\venv\Scripts\python.exe`
4. Recarregue a janela (Ctrl+Shift+P > Developer: Reload Window)

**Para atualizar pip:**
```powershell
python -m pip install --upgrade pip
```

### Estrutura do Projeto
```
1° Project/
├── venv/              # Ambiente virtual Python
├── Untitled-1.ipynb   # Seus notebooks aqui
└── SETUP_JUPYTER.md   # Este arquivo
```

---

**Data de Setup**: 17/01/2026  
**Versão Python**: 3.13.9  
**Status**: ✅ Pronto para usar!
