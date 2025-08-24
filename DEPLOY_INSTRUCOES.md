# 🚀 INSTRUÇÕES DE DEPLOY - SISTEMA TRIBUTÁRIO

## 📋 Pré-requisitos
- Conta no [GitHub](https://github.com)
- Conta no [Render.com](https://render.com)
- Git instalado no computador

## 🔄 PASSO A PASSO COMPLETO

### 1. PREPARAR O PROJETO LOCAL

```bash
# Navegar para o diretório do projeto
cd "G:\Meu Drive\Projetos Python - Marcos Lima\Caso Prático PIS_COFINS_REFORMA\PROJETO_CASO_PRATICO\sistema_tributario_essencial\home\ubuntu\sistema_tributario"

# Verificar se é um repositório Git
git status

# Se não for, inicializar
git init
```

### 2. CONFIGURAR O REPOSITÓRIO GITHUB

```bash
# Adicionar o repositório remoto
git remote add origin https://github.com/marcoslimafilho2024/casopratico-piscofins-reformatributaria.git

# Verificar se foi adicionado
git remote -v
```

### 3. PREPARAR OS ARQUIVOS PARA COMMIT

```bash
# Adicionar todos os arquivos
git add .

# Fazer o primeiro commit
git commit -m "Configuração inicial do Sistema Tributário - PROF. MARCOS LIMA"

# Enviar para o GitHub
git push -u origin main
```

### 4. CONFIGURAR O RENDER.COM

1. **Acessar o Render.com**
   - Faça login em [render.com](https://render.com)

2. **Criar Novo Serviço**
   - Clique em **"New +"**
   - Selecione **"Web Service"**

3. **Conectar ao GitHub**
   - Clique em **"Connect account"** se necessário
   - Selecione o repositório: `casopratico-piscofins-reformatributaria`

4. **Configurar o Serviço**
   - **Name**: `sistema-tributario-marcos-lima`
   - **Environment**: `Python 3`
   - **Region**: `Oregon (US West)` (ou mais próxima)
   - **Branch**: `main`
   - **Root Directory**: deixar vazio (raiz do projeto)

5. **Configurações Avançadas**
   - **Build Command**: 
     ```bash
     cd frontend-src && npm install && npm run build
     pip install -r requirements.txt
     ```
   - **Start Command**: 
     ```bash
     gunicorn src.main:app --bind 0.0.0.0:$PORT
     ```

6. **Variáveis de Ambiente**
   - **FLASK_ENV**: `production`
   - **RENDER**: `true`

7. **Criar o Serviço**
   - Clique em **"Create Web Service"**

### 5. AGUARDAR O BUILD E DEPLOY

- O Render começará a construir automaticamente
- Aguarde a mensagem **"Deploy successful"**
- A URL será: `https://sistema-tributario-marcos-lima.onrender.com`

## 🔧 ARQUIVOS IMPORTANTES INCLUÍDOS

✅ **Backend Python**
- `src/main.py` - Aplicação Flask principal
- `src/models/` - Modelos do banco de dados
- `src/routes/` - Rotas da API
- `requirements.txt` - Dependências Python

✅ **Frontend React**
- `frontend-src/` - Código fonte React
- `frontend-src/App.jsx` - Componente principal
- `frontend-src/App.css` - Estilos (tema preto)

✅ **Configuração Deploy**
- `render.yaml` - Configuração Render.com
- `Procfile` - Configuração para Heroku/Render
- `runtime.txt` - Versão Python
- `.gitignore` - Arquivos ignorados pelo Git

✅ **Documentação**
- `README.md` - Documentação principal
- `DEPLOY_INSTRUCOES.md` - Este arquivo

## 🚨 SOLUÇÃO DE PROBLEMAS

### Erro de Build
- Verificar se todas as dependências estão no `requirements.txt`
- Verificar se o Node.js está configurado no Render

### Erro de Runtime
- Verificar as variáveis de ambiente
- Verificar os logs no dashboard do Render

### Erro de CORS
- O CORS já está configurado no `main.py`

## 📱 TESTE FINAL

Após o deploy:
1. Acesse a URL fornecida pelo Render
2. Teste todas as funcionalidades:
   - Cadastro de participantes
   - Adição de produtos
   - Cálculos PIS/COFINS
   - Interface responsiva

## 🔄 ATUALIZAÇÕES FUTURAS

Para atualizar o sistema:
```bash
git add .
git commit -m "Descrição da atualização"
git push origin main
```

O Render fará deploy automático em alguns minutos.

---

**PROF. MARCOS LIMA**  
*Sistema de Cálculo Tributário - PIS/COFINS e CBS*
