#!/usr/bin/env python3
"""
Script para executar análises de segurança automatizadas
Demonstra uso do Bandit e outras ferramentas de segurança
"""

import subprocess
import sys
import json
import os
from pathlib import Path


class SecurityAnalyzer:
    """Classe para executar análises de segurança"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent.parent
        self.results_dir = Path(__file__).parent / "security-reports"
        self.results_dir.mkdir(exist_ok=True)
    
    def run_bandit_analysis(self):
        """
        Executa análise de segurança com Bandit
        """
        print("🔒 Executando análise de segurança com Bandit...")
        print("-" * 50)
        
        # Diretórios para analisar
        target_dirs = [
            self.project_root / "exercicio1-testes-unitarios",
            self.project_root / "exercicio2-testes-integracao",
            Path(__file__).parent
        ]
        
        for target_dir in target_dirs:
            if not target_dir.exists():
                continue
                
            print(f"\n📁 Analisando: {target_dir.name}")
            
            # Análise em formato texto
            try:
                result = subprocess.run([
                    sys.executable, "-m", "bandit", 
                    "-r", str(target_dir),
                    "-f", "txt"
                ], capture_output=True, text=True, timeout=60)
                
                print("STDOUT:", result.stdout)
                if result.stderr:
                    print("STDERR:", result.stderr)
                
                # Salva relatório em arquivo
                report_file = self.results_dir / f"bandit-{target_dir.name}.txt"
                with open(report_file, 'w', encoding='utf-8') as f:
                    f.write(f"Relatório Bandit para {target_dir.name}\n")
                    f.write("=" * 50 + "\n\n")
                    f.write(result.stdout)
                    if result.stderr:
                        f.write("\nERROS:\n")
                        f.write(result.stderr)
                
                print(f"📄 Relatório salvo em: {report_file}")
                
            except subprocess.TimeoutExpired:
                print("⏰ Timeout na análise do Bandit")
            except Exception as e:
                print(f"❌ Erro ao executar Bandit: {e}")
            
            # Análise em formato JSON
            try:
                json_result = subprocess.run([
                    sys.executable, "-m", "bandit",
                    "-r", str(target_dir),
                    "-f", "json"
                ], capture_output=True, text=True, timeout=60)
                
                if json_result.stdout:
                    json_report_file = self.results_dir / f"bandit-{target_dir.name}.json"
                    with open(json_report_file, 'w', encoding='utf-8') as f:
                        f.write(json_result.stdout)
                    print(f"📊 Relatório JSON salvo em: {json_report_file}")
                    
                    # Analisa resultados JSON
                    self._analyze_bandit_json(json_result.stdout, target_dir.name)
                
            except Exception as e:
                print(f"❌ Erro ao gerar relatório JSON: {e}")
    
    def _analyze_bandit_json(self, json_output: str, target_name: str):
        """Analisa os resultados JSON do Bandit"""
        try:
            data = json.loads(json_output)
            results = data.get('results', [])
            
            if not results:
                print(f"✅ {target_name}: Nenhuma vulnerabilidade encontrada!")
                return
            
            print(f"\n🚨 {target_name}: {len(results)} problema(s) encontrado(s)")
            
            # Agrupa por severidade
            by_severity = {}
            for result in results:
                severity = result.get('issue_severity', 'UNKNOWN')
                if severity not in by_severity:
                    by_severity[severity] = []
                by_severity[severity].append(result)
            
            for severity, issues in by_severity.items():
                print(f"   {severity}: {len(issues)} problema(s)")
                
                # Mostra os 3 primeiros de cada severidade
                for i, issue in enumerate(issues[:3]):
                    print(f"      - {issue.get('test_name', 'N/A')}: {issue.get('issue_text', 'N/A')}")
                    print(f"        Arquivo: {issue.get('filename', 'N/A')}:{issue.get('line_number', 'N/A')}")
                
                if len(issues) > 3:
                    print(f"      ... e mais {len(issues) - 3} problema(s)")
        
        except json.JSONDecodeError:
            print("❌ Erro ao analisar resultados JSON do Bandit")
    
    def run_safety_check(self):
        """
        Executa verificação de vulnerabilidades com Safety
        """
        print("\n🛡️ Executando verificação de vulnerabilidades com Safety...")
        print("-" * 60)
        
        try:
            # Verifica vulnerabilidades conhecidas
            result = subprocess.run([
                sys.executable, "-m", "safety", "check"
            ], capture_output=True, text=True, timeout=120)
            
            print("RESULTADO SAFETY:")
            print(result.stdout)
            
            if result.stderr:
                print("AVISOS/ERROS:")
                print(result.stderr)
            
            # Salva relatório
            safety_report = self.results_dir / "safety-report.txt"
            with open(safety_report, 'w', encoding='utf-8') as f:
                f.write("Relatório Safety - Vulnerabilidades Conhecidas\n")
                f.write("=" * 50 + "\n\n")
                f.write(result.stdout)
                if result.stderr:
                    f.write("\nAvisos/Erros:\n")
                    f.write(result.stderr)
            
            print(f"📄 Relatório Safety salvo em: {safety_report}")
            
            # Verifica resultado
            if result.returncode == 0:
                print("✅ Nenhuma vulnerabilidade conhecida encontrada!")
            else:
                print("🚨 Vulnerabilidades encontradas! Verifique o relatório.")
        
        except subprocess.TimeoutExpired:
            print("⏰ Timeout na verificação do Safety")
        except Exception as e:
            print(f"❌ Erro ao executar Safety: {e}")
    
    def run_pip_audit(self):
        """
        Executa verificação com pip-audit (alternativa ao Safety)
        """
        print("\n🔍 Tentando executar pip-audit...")
        print("-" * 40)
        
        try:
            # Verifica se pip-audit está instalado
            subprocess.run([
                sys.executable, "-m", "pip", "install", "pip-audit"
            ], capture_output=True, timeout=60)
            
            # Executa pip-audit
            result = subprocess.run([
                sys.executable, "-m", "pip_audit"
            ], capture_output=True, text=True, timeout=120)
            
            print("RESULTADO PIP-AUDIT:")
            print(result.stdout)
            
            if result.stderr:
                print("AVISOS/ERROS:")
                print(result.stderr)
            
            # Salva relatório
            audit_report = self.results_dir / "pip-audit-report.txt"
            with open(audit_report, 'w', encoding='utf-8') as f:
                f.write("Relatório pip-audit\n")
                f.write("=" * 30 + "\n\n")
                f.write(result.stdout)
                if result.stderr:
                    f.write("\nAvisos/Erros:\n")
                    f.write(result.stderr)
            
            print(f"📄 Relatório pip-audit salvo em: {audit_report}")
        
        except Exception as e:
            print(f"ℹ️ pip-audit não disponível ou erro: {e}")
    
    def check_file_permissions(self):
        """
        Verifica permissões de arquivos sensíveis
        """
        print("\n🔐 Verificando permissões de arquivos...")
        print("-" * 45)
        
        sensitive_patterns = [
            "*.key", "*.pem", "*.p12", "*.pfx",
            ".env", "config.ini", "settings.py",
            "credentials.json", "secrets.yaml"
        ]
        
        issues_found = False
        
        for pattern in sensitive_patterns:
            files = list(self.project_root.rglob(pattern))
            
            for file_path in files:
                try:
                    stat = file_path.stat()
                    mode = oct(stat.st_mode)[-3:]
                    
                    # Verifica se arquivo é muito permissivo (ex: 777, 666)
                    if mode in ['777', '776', '775', '666', '664']:
                        print(f"⚠️ Arquivo com permissões inseguras: {file_path}")
                        print(f"   Permissões: {mode}")
                        issues_found = True
                
                except Exception as e:
                    print(f"❌ Erro ao verificar {file_path}: {e}")
        
        if not issues_found:
            print("✅ Nenhum arquivo com permissões suspeitas encontrado")
    
    def generate_summary_report(self):
        """
        Gera relatório resumido de segurança
        """
        print("\n📋 Gerando relatório resumido...")
        print("-" * 35)
        
        summary_file = self.results_dir / "security-summary.md"
        
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write("# 🔒 Relatório de Segurança\n\n")
            f.write(f"**Data:** {subprocess.run(['date'], capture_output=True, text=True).stdout.strip()}\n\n")
            
            f.write("## 📊 Ferramentas Executadas\n\n")
            f.write("- ✅ Bandit (análise estática de código Python)\n")
            f.write("- ✅ Safety (verificação de vulnerabilidades conhecidas)\n")
            f.write("- ✅ Verificação de permissões de arquivos\n\n")
            
            f.write("## 📁 Arquivos Analisados\n\n")
            
            # Lista arquivos dos relatórios
            report_files = list(self.results_dir.glob("*.txt")) + list(self.results_dir.glob("*.json"))
            
            for report_file in report_files:
                f.write(f"- `{report_file.name}`\n")
            
            f.write("\n## 🎯 Recomendações\n\n")
            f.write("1. Revisar todos os problemas HIGH e MEDIUM encontrados pelo Bandit\n")
            f.write("2. Atualizar dependências com vulnerabilidades conhecidas\n")
            f.write("3. Implementar análise de segurança no pipeline CI/CD\n")
            f.write("4. Configurar verificações automáticas periódicas\n")
            f.write("5. Treinar equipe em práticas de código seguro\n\n")
            
            f.write("## 📚 Recursos Adicionais\n\n")
            f.write("- [OWASP Top 10](https://owasp.org/www-project-top-ten/)\n")
            f.write("- [Bandit Documentation](https://bandit.readthedocs.io/)\n")
            f.write("- [Python Security Guidelines](https://python.org/dev/security/)\n")
        
        print(f"📄 Relatório resumido salvo em: {summary_file}")
    
    def run_full_security_scan(self):
        """Executa análise completa de segurança"""
        print("🔒 INICIANDO ANÁLISE COMPLETA DE SEGURANÇA")
        print("=" * 50)
        
        self.run_bandit_analysis()
        self.run_safety_check()
        self.run_pip_audit()
        self.check_file_permissions()
        self.generate_summary_report()
        
        print("\n✅ ANÁLISE DE SEGURANÇA CONCLUÍDA!")
        print("=" * 50)
        print(f"📁 Todos os relatórios salvos em: {self.results_dir}")
        print("\n💡 PRÓXIMOS PASSOS:")
        print("1. Revisar todos os relatórios gerados")
        print("2. Corrigir vulnerabilidades HIGH e MEDIUM")
        print("3. Integrar verificações no pipeline CI/CD")
        print("4. Agendar execução periódica")


def main():
    """Executa análise de segurança"""
    analyzer = SecurityAnalyzer()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "bandit":
            analyzer.run_bandit_analysis()
        elif sys.argv[1] == "safety":
            analyzer.run_safety_check()
        elif sys.argv[1] == "permissions":
            analyzer.check_file_permissions()
        else:
            print("Uso: python security_analyzer.py [bandit|safety|permissions]")
    else:
        analyzer.run_full_security_scan()


if __name__ == "__main__":
    main()