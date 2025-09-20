import pytest
import sqlite3
import requests
from unittest.mock import patch, Mock
from servico import BancoDados, ServicoUsuario, ApiClient


class TestBancoDados:
    """Testes para a classe BancoDados"""
    
    def test_conectar_banco_memoria(self):
        """Testa conexão com banco em memória"""
        banco = BancoDados()
        conn, cursor = banco.conectar_banco()
        
        assert conn is not None
        assert cursor is not None
        
        # Verifica se tabela foi criada
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='usuarios'")
        tabela = cursor.fetchone()
        assert tabela is not None
        assert tabela[0] == 'usuarios'
        
        banco.fechar_conexao()
    
    def test_conectar_banco_arquivo(self, tmp_path):
        """Testa conexão com banco em arquivo temporário"""
        db_file = tmp_path / "test.db"
        banco = BancoDados(str(db_file))
        
        conn, cursor = banco.conectar_banco()
        assert conn is not None
        
        # Verifica se arquivo foi criado
        assert db_file.exists()
        
        banco.fechar_conexao()


class TestServicoUsuario:
    """Testes para integração do ServicoUsuario com banco de dados"""
    
    @pytest.fixture
    def servico(self):
        """Fixture que cria um serviço com banco em memória"""
        banco = BancoDados(':memory:')
        return ServicoUsuario(banco)
    
    def test_cadastrar_usuario_sucesso(self, servico):
        """Testa cadastro bem-sucedido de usuário"""
        resultado = servico.cadastrar_usuario("João Silva", "joao@email.com")
        
        assert resultado is not None
        assert resultado[1] == "João Silva"  # nome
        assert resultado[2] == "joao@email.com"  # email
        assert resultado[3] == 1  # ativo
    
    def test_cadastrar_usuario_sem_email(self, servico):
        """Testa cadastro de usuário sem email"""
        resultado = servico.cadastrar_usuario("Maria Santos")
        
        assert resultado is not None
        assert resultado[1] == "Maria Santos"
        assert resultado[2] is None  # email
        assert resultado[3] == 1  # ativo
    
    def test_cadastrar_usuario_nome_vazio(self, servico):
        """Testa erro ao cadastrar usuário com nome vazio"""
        with pytest.raises(ValueError, match="Nome é obrigatório"):
            servico.cadastrar_usuario("")
        
        with pytest.raises(ValueError, match="Nome é obrigatório"):
            servico.cadastrar_usuario("   ")
        
        with pytest.raises(ValueError, match="Nome é obrigatório"):
            servico.cadastrar_usuario(None)
    
    def test_cadastrar_usuario_email_duplicado(self, servico):
        """Testa erro ao cadastrar usuários com email duplicado"""
        # Cadastra primeiro usuário
        servico.cadastrar_usuario("João", "joao@email.com")
        
        # Tenta cadastrar segundo usuário com mesmo email
        with pytest.raises(sqlite3.IntegrityError, match="Email joao@email.com já existe"):
            servico.cadastrar_usuario("Pedro", "joao@email.com")
    
    def test_buscar_usuario_existente(self, servico):
        """Testa busca de usuário existente"""
        # Cadastra usuário
        usuario_cadastrado = servico.cadastrar_usuario("Ana", "ana@email.com")
        user_id = usuario_cadastrado[0]
        
        # Busca usuário
        resultado = servico.buscar_usuario(user_id)
        
        assert resultado is not None
        assert resultado[0] == user_id
        assert resultado[1] == "Ana"
        assert resultado[2] == "ana@email.com"
    
    def test_buscar_usuario_inexistente(self, servico):
        """Testa busca de usuário que não existe"""
        resultado = servico.buscar_usuario(999)
        assert resultado is None
    
    def test_listar_usuarios_ativos(self, servico):
        """Testa listagem de usuários ativos"""
        # Cadastra alguns usuários
        servico.cadastrar_usuario("João", "joao@email.com")
        servico.cadastrar_usuario("Maria", "maria@email.com")
        servico.cadastrar_usuario("Pedro")
        
        usuarios = servico.listar_usuarios_ativos()
        
        assert len(usuarios) == 3
        assert all(usuario[3] == 1 for usuario in usuarios)  # Todos ativos
    
    def test_desativar_usuario(self, servico):
        """Testa desativação de usuário"""
        # Cadastra usuário
        usuario = servico.cadastrar_usuario("Carlos", "carlos@email.com")
        user_id = usuario[0]
        
        # Desativa usuário
        sucesso = servico.desativar_usuario(user_id)
        assert sucesso is True
        
        # Verifica se não aparece na lista de ativos
        usuarios_ativos = servico.listar_usuarios_ativos()
        user_ids_ativos = [u[0] for u in usuarios_ativos]
        assert user_id not in user_ids_ativos
        
        # Mas ainda existe no banco (busca direta)
        usuario_encontrado = servico.buscar_usuario(user_id)
        assert usuario_encontrado is not None
        assert usuario_encontrado[3] == 0  # Inativo
    
    def test_desativar_usuario_inexistente(self, servico):
        """Testa desativação de usuário que não existe"""
        sucesso = servico.desativar_usuario(999)
        assert sucesso is False


class TestApiClient:
    """Testes para integração com APIs externas"""
    
    @patch('servico.requests.get')
    def test_buscar_usuario_externo_sucesso(self, mock_get):
        """Testa busca bem-sucedida de usuário externo"""
        # Mock da resposta da API
        mock_response = Mock()
        mock_response.json.return_value = {
            "id": 1,
            "name": "Leanne Graham",
            "username": "Bret",
            "email": "Sincere@april.biz"
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        resultado = ApiClient.buscar_usuario_externo(1)
        
        assert resultado["id"] == 1
        assert resultado["name"] == "Leanne Graham"
        assert resultado["email"] == "Sincere@april.biz"
        
        mock_get.assert_called_once_with(
            "https://jsonplaceholder.typicode.com/users/1", 
            timeout=10
        )
    
    @patch('servico.requests.get')
    def test_buscar_usuario_externo_erro_http(self, mock_get):
        """Testa erro HTTP ao buscar usuário externo"""
        mock_get.side_effect = requests.RequestException("Erro de conexão")
        
        with pytest.raises(requests.RequestException, match="Erro ao buscar usuário 1"):
            ApiClient.buscar_usuario_externo(1)
    
    @patch('servico.requests.post')
    def test_criar_post_externo_sucesso(self, mock_post):
        """Testa criação bem-sucedida de post externo"""
        # Mock da resposta da API
        mock_response = Mock()
        mock_response.json.return_value = {
            "id": 101,
            "userId": 1,
            "title": "Meu Post",
            "body": "Conteúdo do post"
        }
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response
        
        resultado = ApiClient.criar_post_externo(1, "Meu Post", "Conteúdo do post")
        
        assert resultado["id"] == 101
        assert resultado["userId"] == 1
        assert resultado["title"] == "Meu Post"
        
        mock_post.assert_called_once_with(
            "https://jsonplaceholder.typicode.com/posts",
            json={
                "userId": 1,
                "title": "Meu Post",
                "body": "Conteúdo do post"
            },
            timeout=10
        )
    
    @patch('servico.requests.post')
    def test_criar_post_externo_erro(self, mock_post):
        """Testa erro ao criar post externo"""
        mock_post.side_effect = requests.RequestException("Erro de rede")
        
        with pytest.raises(requests.RequestException, match="Erro ao criar post"):
            ApiClient.criar_post_externo(1, "Título", "Corpo")


class TestIntegracaoCompleta:
    """Testes de integração completa entre componentes"""
    
    @pytest.fixture
    def setup_completo(self):
        """Setup para testes de integração completa"""
        banco = BancoDados(':memory:')
        servico = ServicoUsuario(banco)
        return servico
    
    def test_fluxo_completo_usuario(self, setup_completo):
        """Testa fluxo completo: cadastrar -> buscar -> listar -> desativar"""
        servico = setup_completo
        
        # 1. Cadastrar usuário
        usuario = servico.cadastrar_usuario("João Integração", "joao.int@email.com")
        user_id = usuario[0]
        assert usuario[1] == "João Integração"
        
        # 2. Buscar usuário cadastrado
        usuario_encontrado = servico.buscar_usuario(user_id)
        assert usuario_encontrado[1] == "João Integração"
        assert usuario_encontrado[3] == 1  # Ativo
        
        # 3. Verificar na lista de ativos
        usuarios_ativos = servico.listar_usuarios_ativos()
        assert any(u[0] == user_id for u in usuarios_ativos)
        
        # 4. Desativar usuário
        sucesso = servico.desativar_usuario(user_id)
        assert sucesso is True
        
        # 5. Verificar que não está mais na lista de ativos
        usuarios_ativos = servico.listar_usuarios_ativos()
        assert not any(u[0] == user_id for u in usuarios_ativos)
        
        # 6. Mas ainda existe no banco (inativo)
        usuario_inativo = servico.buscar_usuario(user_id)
        assert usuario_inativo is not None
        assert usuario_inativo[3] == 0  # Inativo