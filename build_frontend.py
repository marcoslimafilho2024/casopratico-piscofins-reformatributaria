#!/usr/bin/env python3
"""
Script para automatizar o build do frontend React
Este script deve ser executado antes do deploy
"""

import os
import subprocess
import shutil
import sys

def run_command(command, cwd=None):
    """Executa um comando e retorna o resultado"""
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            cwd=cwd, 
            check=True, 
            capture_output=True, 
            text=True
        )
        print(f"✅ Comando executado com sucesso: {command}")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao executar comando: {command}")
        print(f"Erro: {e.stderr}")
        return None

def build_frontend():
    """Constrói o frontend React"""
    print("🚀 Iniciando build do frontend...")
    
    # Verificar se o diretório frontend-src existe
    if not os.path.exists("frontend-src"):
        print("❌ Diretório frontend-src não encontrado!")
        return False
    
    # Navegar para o diretório frontend-src
    os.chdir("frontend-src")
    
    # Instalar dependências
    print("📦 Instalando dependências npm...")
    if not run_command("npm install"):
        return False
    
    # Fazer build
    print("🔨 Fazendo build do React...")
    if not run_command("npm run build"):
        return False
    
    # Voltar para o diretório raiz
    os.chdir("..")
    
    # Verificar se o build foi criado
    if os.path.exists("frontend-src/build"):
        print("✅ Build do frontend criado com sucesso!")
        
        # Copiar para static se necessário
        if not os.path.exists("src/static"):
            os.makedirs("src/static")
        
        # Limpar diretório static existente
        if os.path.exists("src/static"):
            shutil.rmtree("src/static")
        
        # Copiar build para static
        shutil.copytree("frontend-src/build", "src/static")
        print("✅ Build copiado para src/static/")
        
        return True
    else:
        print("❌ Build não foi criado!")
        return False

def main():
    """Função principal"""
    print("=" * 50)
    print("🔧 SISTEMA TRIBUTÁRIO - BUILD AUTOMATIZADO")
    print("=" * 50)
    
    # Verificar se estamos no diretório correto
    if not os.path.exists("src/main.py"):
        print("❌ Execute este script no diretório raiz do projeto!")
        sys.exit(1)
    
    # Fazer build do frontend
    if build_frontend():
        print("\n🎉 Build concluído com sucesso!")
        print("📁 Arquivos prontos para deploy:")
        print("   - src/static/ (frontend buildado)")
        print("   - src/ (backend Python)")
        print("   - requirements.txt")
        print("   - render.yaml")
        print("\n🚀 Pronto para fazer commit e push para o GitHub!")
    else:
        print("\n❌ Falha no build!")
        sys.exit(1)

if __name__ == "__main__":
    main()
