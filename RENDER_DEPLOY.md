# 🚀 DEPLOY NO RENDER.COM - PASSO A PASSO

## 📋 CONFIGURAÇÃO MANUAL NO RENDER

### 1. ACESSAR O RENDER
- URL: [https://render.com](https://render.com)
- Faça login com sua conta

### 2. CRIAR NOVO SERVIÇO
- Clique no botão **"New +"** (canto superior direito)
- Selecione **"Web Service"**

### 3. CONECTAR AO GITHUB
- Clique em **"Connect account"** se necessário
- Autorize o acesso ao GitHub
- Selecione o repositório: `casopratico-piscofins-reformatributaria`

### 4. CONFIGURAR O SERVIÇO

#### Informações Básicas:
- **Name**: `sistema-tributario-marcos-lima`
- **Environment**: `Python 3`
- **Region**: `Oregon (US West)` (ou região mais próxima)
- **Branch**: `main`
- **Root Directory**: deixar vazio

#### Configurações Avançadas:
- **Build Command**: 
```bash
cd frontend-src && npm install && npm run build
pip install -r requirements.txt
```

- **Start Command**: 
```bash
gunicorn src.main:app --bind 0.0.0.0:$PORT
```

### 5. VARIÁVEIS DE AMBIENTE
Adicione estas variáveis:
- **FLASK_ENV**: `production`
- **RENDER**: `true`

### 6. PLANO DE SERVIÇO
- Selecione **"Free"** para começar
- Clique em **"Create Web Service"**

## 🔄 PROCESSO DE BUILD

### Fase 1: Instalação de Dependências
- O Render instalará o Node.js automaticamente
- Executará `npm install` no diretório `frontend-src`
- Executará `pip install -r requirements.txt`

### Fase 2: Build do Frontend
- Executará `npm run build`
- Criará a pasta `build` com arquivos otimizados

### Fase 3: Deploy
- Iniciará o servidor Flask com Gunicorn
- URL será: `https://sistema-tributario-marcos-lima.onrender.com`

## ⏱️ TEMPO ESTIMADO
- **Build**: 5-10 minutos
- **Primeiro deploy**: 2-3 minutos
- **Deploys futuros**: 1-2 minutos

## 🚨 MONITORAMENTO

### Logs de Build
- Acompanhe o progresso na aba "Build Logs"
- Verifique se não há erros de dependências

### Logs de Runtime
- Na aba "Logs" após o deploy
- Verifique se o servidor está rodando

### Status do Serviço
- **Building**: Em construção
- **Deploying**: Fazendo deploy
- **Live**: Serviço ativo

## 🔧 SOLUÇÃO DE PROBLEMAS

### Erro: "Build failed"
- Verificar se todas as dependências estão no `requirements.txt`
- Verificar se o Node.js está configurado

### Erro: "Runtime error"
- Verificar as variáveis de ambiente
- Verificar os logs de runtime

### Erro: "Port already in use"
- O Render gerencia automaticamente as portas

## 📱 TESTE APÓS DEPLOY

1. **Acessar a URL**: `https://sistema-tributario-marcos-lima.onrender.com`
2. **Verificar funcionalidades**:
   - ✅ Interface carrega
   - ✅ Navegação funciona
   - ✅ Formulários respondem
   - ✅ Cálculos funcionam

## 🔄 ATUALIZAÇÕES AUTOMÁTICAS

- Cada `git push` para `main` dispara novo deploy
- O Render detecta mudanças automaticamente
- Deploy em background sem interrupção

## 💰 CUSTOS

- **Plano Free**: $0/mês
- **Limitações**: 
  - 750 horas/mês
  - 512MB RAM
  - Sleep após 15 min inativo

---

**PROF. MARCOS LIMA**  
*Sistema de Cálculo Tributário - Deploy Automatizado*
