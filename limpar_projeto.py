#!/usr/bin/env python3
"""
Script para limpar arquivos desnecessários do projeto
Remove arquivos que não são necessários para o deploy
"""

import os
import shutil
import glob

def remove_files_and_dirs():
    """Remove arquivos e diretórios desnecessários"""
    
    # Lista de arquivos para remover
    files_to_remove = [
        # Arquivos de sistema Windows
        "desktop.ini",
        
        # Arquivos de dados originais
        "data/ALIQUOTAZEROPISECOFINS.doc",
        "data/IPOG-ProjetodoCasoPráticoFinal.pptx",
        "data/reforma_tributaria.csv",
        "data/REFORMATRIBUTÁRIA-PRODUTOSLC214.xlsx",
        "data/TABELACSTPISECOFINS.doc",
        "data/XML.txt",
        
        # Arquivos de documentação desnecessários
        "INSTALACAO_GIT.md",
        "INSTRUCOES_BUILD.md",
        "INSTRUCOES_DE_USO.md",
        "FRONTEND_ATUALIZACOES.md",
        
        # Arquivos de deploy antigos
        "wsgi.py",
        
        # Arquivo temporário
        "tatus"
    ]
    
    # Lista de diretórios para remover
    dirs_to_remove = [
        "data",  # Pasta de dados originais
        "static/assets"  # Build antigo
    ]
    
    print("🧹 LIMPEZA DO PROJETO - SISTEMA TRIBUTÁRIO")
    print("=" * 50)
    
    # Remover arquivos
    for file_path in files_to_remove:
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
                print(f"✅ Removido: {file_path}")
            except Exception as e:
                print(f"❌ Erro ao remover {file_path}: {e}")
        else:
            print(f"⚠️  Não encontrado: {file_path}")
    
    # Remover diretórios
    for dir_path in dirs_to_remove:
        if os.path.exists(dir_path):
            try:
                shutil.rmtree(dir_path)
                print(f"✅ Removido diretório: {dir_path}")
            except Exception as e:
                print(f"❌ Erro ao remover diretório {dir_path}: {e}")
        else:
            print(f"⚠️  Diretório não encontrado: {dir_path}")
    
    # Remover todos os desktop.ini recursivamente
    desktop_files = glob.glob("**/desktop.ini", recursive=True)
    for desktop_file in desktop_files:
        try:
            os.remove(desktop_file)
            print(f"✅ Removido: {desktop_file}")
        except Exception as e:
            print(f"❌ Erro ao remover {desktop_file}: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 LIMPEZA CONCLUÍDA!")
    print("\n📁 ARQUIVOS ESSENCIAIS MANTIDOS:")
    print("   ✅ src/ (código Python)")
    print("   ✅ frontend-src/ (código React)")
    print("   ✅ requirements.txt")
    print("   ✅ render.yaml")
    print("   ✅ Procfile")
    print("   ✅ runtime.txt")
    print("   ✅ .gitignore")
    print("   ✅ README.md")
    print("   ✅ DEPLOY_INSTRUCOES.md")
    print("   ✅ RENDER_DEPLOY.md")
    print("   ✅ build_frontend.py")
    print("   ✅ limpar_projeto.py")
    
    print("\n🚀 PROJETO PRONTO PARA DEPLOY!")
    print("   Execute: python build_frontend.py")
    print("   Depois: git add . && git commit && git push")

if __name__ == "__main__":
    remove_files_and_dirs()
