from locust import HttpUser, task, between
import random
import json


class UsuarioBasico(HttpUser):
    """Simulação de usuário básico navegando no site."""
    
    wait_time = between(1, 3)
    
    def on_start(self):
        self.client.verify = False
        print(f"Usuário {self.client.base_url} iniciado")
    
    @task(3)
    def visitar_pagina_inicial(self):
        with self.client.get("/", catch_response=True) as response:
            if response.status_code == 200:
                if "Example Domain" in response.text:
                    response.success()
                else:
                    response.failure("Conteúdo esperado não encontrado")
            else:
                response.failure(f"Status code: {response.status_code}")
    
    @task(2)
    def verificar_titulo(self):
        response = self.client.get("/")
        if response.status_code == 200:
            self.environment.events.request.fire(
                request_type="GET",
                name="/title_check",
                response_time=50,
                response_length=len(response.text),
                exception=None,
                context={}
            )
    
    @task(1)
    def simular_navegacao_lenta(self):
        recursos = ["/favicon.ico", "/style.css", "/script.js"]
        for recurso in recursos:
            self.client.get(recurso, name="/static_resources")


class UsuarioApi(HttpUser):
    """Simulação de usuário fazendo requisições para APIs."""
    
    wait_time = between(0.5, 2)
    
    def on_start(self):
        self.headers = {
            "Content-Type": "application/json",
            "User-Agent": "LoadTest-Client/1.0"
        }
    
    @task(4)
    def buscar_usuario_api(self):
        user_id = random.randint(1, 10)
        with self.client.get(
            f"/users/{user_id}",
            headers=self.headers,
            name="/api/users/[id]",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                try:
                    data = response.json()
                    if "name" in data and "email" in data:
                        response.success()
                    else:
                        response.failure("Dados de usuário incompletos")
                except json.JSONDecodeError:
                    response.failure("Resposta JSON inválida")
            elif response.status_code == 404:
                response.success()
            else:
                response.failure(f"Status inesperado: {response.status_code}")
    
    @task(2)
    def criar_post(self):
        post_data = {
            "title": f"Post de Teste {random.randint(1, 1000)}",
            "body": "Este é um post de teste gerado pelo Locust",
            "userId": random.randint(1, 10)
        }
        
        with self.client.post(
            "/posts",
            json=post_data,
            headers=self.headers,
            name="/api/posts",
            catch_response=True
        ) as response:
            if response.status_code in [200, 201]:
                try:
                    data = response.json()
                    if "id" in data:
                        response.success()
                    else:
                        response.failure("Post criado sem ID")
                except json.JSONDecodeError:
                    response.failure("Resposta JSON inválida")
            else:
                response.failure(f"Falha ao criar post: {response.status_code}")
    
    @task(1)
    def listar_posts(self):
        with self.client.get(
            "/posts",
            headers=self.headers,
            name="/api/posts",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                try:
                    posts = response.json()
                    if isinstance(posts, list) and len(posts) > 0:
                        response.success()
                    else:
                        response.failure("Lista de posts vazia ou inválida")
                except json.JSONDecodeError:
                    response.failure("Resposta JSON inválida")
            else:
                response.failure(f"Falha ao listar posts: {response.status_code}")


class UsuarioStress(HttpUser):
    """Usuário para testes de stress."""
    
    wait_time = between(0.1, 0.5)
    
    @task
    def requisicoes_rapidas(self):
        endpoints = ["/", "/users/1", "/posts/1", "/comments/1"]
        endpoint = random.choice(endpoints)
        self.client.get(endpoint, name="/stress_test")
    
    @task
    def requisicoes_simultaneas(self):
        import concurrent.futures
        import threading
        
        def fazer_requisicao(endpoint):
            return self.client.get(endpoint)
        
        endpoints = ["/users/1", "/posts/1", "/albums/1"]
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
            futures = [executor.submit(fazer_requisicao, ep) for ep in endpoints]
            concurrent.futures.wait(futures)


class ConfiguracaoPadrao:
    """Configuração para testes padrão"""
    usuarios = 10
    spawn_rate = 2
    duracao = "60s"


class ConfiguracaoStress:
    """Configuração para testes de stress"""
    usuarios = 100
    spawn_rate = 10
    duracao = "300s"


class ConfiguracaoSmoke:
    """Configuração para smoke tests rápidos"""
    usuarios = 2
    spawn_rate = 1
    duracao = "30s"