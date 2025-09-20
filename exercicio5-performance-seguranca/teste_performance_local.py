#!/usr/bin/env python3
"""
Script de exemplo para testes de performance locais
Demonstra diferentes tipos de teste de performance
"""

import time
import threading
import requests
import concurrent.futures
from typing import List, Dict
import statistics


class PerformanceTester:
    """Classe para executar diferentes tipos de teste de performance"""
    
    def __init__(self, base_url: str = "https://jsonplaceholder.typicode.com"):
        self.base_url = base_url
        self.results = []
    
    def single_request_test(self, endpoint: str = "/users/1") -> Dict:
        """
        Testa uma única requisição e mede o tempo de resposta
        """
        url = f"{self.base_url}{endpoint}"
        
        start_time = time.time()
        try:
            response = requests.get(url, timeout=10)
            end_time = time.time()
            
            response_time = (end_time - start_time) * 1000  # em ms
            
            return {
                "url": url,
                "status_code": response.status_code,
                "response_time_ms": response_time,
                "response_size": len(response.content),
                "success": response.status_code == 200
            }
        except Exception as e:
            end_time = time.time()
            return {
                "url": url,
                "status_code": 0,
                "response_time_ms": (end_time - start_time) * 1000,
                "response_size": 0,
                "success": False,
                "error": str(e)
            }
    
    def concurrent_requests_test(self, endpoint: str = "/users/1", 
                                concurrent_users: int = 10, 
                                requests_per_user: int = 5) -> List[Dict]:
        """
        Testa requisições concorrentes simulando múltiplos usuários
        """
        results = []
        
        def user_session():
            user_results = []
            for _ in range(requests_per_user):
                result = self.single_request_test(endpoint)
                user_results.append(result)
                time.sleep(0.1)  # Pequena pausa entre requisições
            return user_results
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=concurrent_users) as executor:
            futures = [executor.submit(user_session) for _ in range(concurrent_users)]
            
            for future in concurrent.futures.as_completed(futures):
                try:
                    user_results = future.result()
                    results.extend(user_results)
                except Exception as e:
                    print(f"Erro na sessão do usuário: {e}")
        
        return results
    
    def stress_test(self, endpoint: str = "/users/1", 
                   duration_seconds: int = 30) -> List[Dict]:
        """
        Teste de stress: máximo de requisições possível em um tempo determinado
        """
        results = []
        start_time = time.time()
        
        def make_continuous_requests():
            while time.time() - start_time < duration_seconds:
                result = self.single_request_test(endpoint)
                results.append(result)
        
        # Usar múltiplas threads para stress
        threads = []
        num_threads = 5
        
        for _ in range(num_threads):
            thread = threading.Thread(target=make_continuous_requests)
            threads.append(thread)
            thread.start()
        
        for thread in threads:
            thread.join()
        
        return results
    
    def analyze_results(self, results: List[Dict]) -> Dict:
        """
        Analisa os resultados dos testes e gera estatísticas
        """
        if not results:
            return {"error": "Nenhum resultado para analisar"}
        
        successful_results = [r for r in results if r.get("success", False)]
        failed_results = [r for r in results if not r.get("success", False)]
        
        response_times = [r["response_time_ms"] for r in successful_results]
        
        if not response_times:
            return {"error": "Nenhuma requisição bem-sucedida"}
        
        analysis = {
            "total_requests": len(results),
            "successful_requests": len(successful_results),
            "failed_requests": len(failed_results),
            "success_rate": len(successful_results) / len(results) * 100,
            "response_times": {
                "min_ms": min(response_times),
                "max_ms": max(response_times),
                "avg_ms": statistics.mean(response_times),
                "median_ms": statistics.median(response_times),
                "p95_ms": self._percentile(response_times, 95),
                "p99_ms": self._percentile(response_times, 99)
            },
            "throughput_rps": len(successful_results) / (max(response_times) / 1000) if response_times else 0
        }
        
        return analysis
    
    def _percentile(self, data: List[float], percentile: int) -> float:
        """Calcula o percentil dos dados"""
        sorted_data = sorted(data)
        index = int((percentile / 100) * len(sorted_data))
        if index >= len(sorted_data):
            index = len(sorted_data) - 1
        return sorted_data[index]
    
    def print_analysis(self, analysis: Dict):
        """Imprime análise formatada"""
        if "error" in analysis:
            print(f"❌ Erro na análise: {analysis['error']}")
            return
        
        print("\n" + "="*60)
        print("📊 RELATÓRIO DE PERFORMANCE")
        print("="*60)
        print(f"📈 Total de requisições: {analysis['total_requests']}")
        print(f"✅ Requisições bem-sucedidas: {analysis['successful_requests']}")
        print(f"❌ Requisições falharam: {analysis['failed_requests']}")
        print(f"🎯 Taxa de sucesso: {analysis['success_rate']:.2f}%")
        
        rt = analysis['response_times']
        print(f"\n⏱️  TEMPOS DE RESPOSTA:")
        print(f"   Mínimo: {rt['min_ms']:.2f}ms")
        print(f"   Máximo: {rt['max_ms']:.2f}ms")
        print(f"   Média: {rt['avg_ms']:.2f}ms")
        print(f"   Mediana: {rt['median_ms']:.2f}ms")
        print(f"   95º percentil: {rt['p95_ms']:.2f}ms")
        print(f"   99º percentil: {rt['p99_ms']:.2f}ms")
        
        print(f"\n🚀 Throughput: {analysis['throughput_rps']:.2f} req/s")
        print("="*60)


def main():
    """Executa diferentes tipos de teste de performance"""
    
    print("🚀 Iniciando Testes de Performance")
    print("===================================")
    
    tester = PerformanceTester()
    
    # Teste 1: Requisição única
    print("\n1️⃣ Teste de Requisição Única")
    print("-" * 30)
    single_result = tester.single_request_test()
    print(f"URL: {single_result['url']}")
    print(f"Status: {single_result['status_code']}")
    print(f"Tempo: {single_result['response_time_ms']:.2f}ms")
    print(f"Tamanho: {single_result['response_size']} bytes")
    
    # Teste 2: Requisições concorrentes
    print("\n2️⃣ Teste de Concorrência")
    print("-" * 30)
    print("Executando 5 usuários simultâneos, 3 requisições cada...")
    concurrent_results = tester.concurrent_requests_test(
        concurrent_users=5, 
        requests_per_user=3
    )
    analysis = tester.analyze_results(concurrent_results)
    tester.print_analysis(analysis)
    
    # Teste 3: Teste de stress (curto para demonstração)
    print("\n3️⃣ Teste de Stress (15 segundos)")
    print("-" * 30)
    print("Executando teste de stress por 15 segundos...")
    stress_results = tester.stress_test(duration_seconds=15)
    stress_analysis = tester.analyze_results(stress_results)
    tester.print_analysis(stress_analysis)
    
    # Teste 4: Diferentes endpoints
    print("\n4️⃣ Teste de Diferentes Endpoints")
    print("-" * 30)
    endpoints = ["/users/1", "/posts/1", "/albums/1", "/comments/1"]
    
    for endpoint in endpoints:
        print(f"\nTestando {endpoint}...")
        result = tester.single_request_test(endpoint)
        status = "✅" if result['success'] else "❌"
        print(f"{status} {endpoint}: {result['response_time_ms']:.2f}ms")
    
    print("\n✅ Testes de performance concluídos!")
    print("\n💡 Dicas para usar o Locust:")
    print("   - Para testes mais completos, use: locust -f locustfile.py")
    print("   - Interface web: http://localhost:8089")
    print("   - Teste headless: locust -f locustfile.py --headless -u 10 -r 2 -t 60s")


if __name__ == "__main__":
    main()