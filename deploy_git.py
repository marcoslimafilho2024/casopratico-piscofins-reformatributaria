#!/usr/bin/env python3
"""
Script para automatizar o deploy no GitHub
Resolve todos os problemas de configuração Git
"""

import os
import subprocess
import sys

def run_command(command, cwd=None):
    """Executa um comando e retorna o resultado"""
    try:
        print(f"🔄 Executando: {command}")
        result = subprocess.run(
            command, 
            shell=True, 
            cwd=cwd, 
            check=True, 
            capture_output=True, 
            text=True
        )
        print(f"✅ Sucesso: {command}")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro: {command}")
        print(f"Erro: {e.stderr}")
        return None

def deploy_to_github():
    """Faz deploy completo para o GitHub"""
    
    print("🚀 DEPLOY AUTOMATIZADO PARA GITHUB")
    print("=" * 50)
    
    # 1. Verificar se estamos no diretório correto
    if not os.path.exists("src/main.py"):
        print("❌ Execute este script no diretório raiz do projeto!")
        sys.exit(1)
    
    # 2. Inicializar Git (se necessário)
    if not os.path.exists(".git"):
        print("📁 Inicializando repositório Git...")
        run_command("git init")
    
    # 3. Adicionar repositório remoto
    print("🔗 Configurando repositório remoto...")
    run_command("git remote remove origin")
    run_command("git remote add origin https://github.com/marcoslimafilho2024/casopratico-piscofins-reformatributaria.git")
    
    # 4. Verificar remoto
    print("🔍 Verificando configuração remota...")
    remote_info = run_command("git remote -v")
    if remote_info:
        print(f"✅ Remoto configurado:\n{remote_info}")
    
    # 5. Adicionar todos os arquivos
    print("📦 Adicionando arquivos...")
    run_command("git add .")
    
    # 6. Verificar status
    print("📊 Status do repositório:")
    status = run_command("git status")
    if status:
        print(status)
    
    # 7. Fazer commit
    print("💾 Fazendo commit...")
    commit_msg = "Sistema Tributario - PROF. MARCOS LIMA - Deploy completo e organizado"
    run_command(f'git commit -m "{commit_msg}"')
    
    # 8. Verificar branch atual
    print("🌿 Verificando branch...")
    branch_info = run_command("git branch --show-current")
    current_branch = branch_info.strip() if branch_info else "main"
    print(f"✅ Branch atual: {current_branch}")
    
    # 9. Fazer push
    print("🚀 Enviando para GitHub...")
    push_result = run_command(f"git push -u origin {current_branch}")
    
    if push_result:
        print("\n🎉 DEPLOY CONCLUÍDO COM SUCESSO!")
        print("=" * 50)
        print("✅ Repositório configurado")
        print("✅ Arquivos enviados")
        print("✅ GitHub sincronizado")
        print("\n🌐 Acesse: https://github.com/marcoslimafilho2024/casopratico-piscofins-reformatributaria")
        print("\n🚀 Próximo passo: Configurar Render.com")
    else:
        print("\n❌ Erro no push. Verifique as configurações.")
        print("💡 Dica: Verifique se o repositório existe no GitHub")

if __name__ == "__main__":
    deploy_to_github()
