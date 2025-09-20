import sqlite3
import requests
from typing import Optional, Tuple, Dict, Any


class BancoDados:
    """Classe para gerenciar conexões com banco de dados SQLite"""
    
    def __init__(self, db_path: str = ':memory:'):
        self.db_path = db_path
        self.conn = None
        self.cursor = None
    
    def conectar_banco(self) -> Tuple[sqlite3.Connection, sqlite3.Cursor]:
        """
        Estabelece conexão com o banco de dados e cria tabelas necessárias.
        
        Returns:
            Tupla com conexão e cursor do banco
        """
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()
        
        # Criar tabela de usuários se não existir
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT UNIQUE,
                ativo BOOLEAN DEFAULT 1
            )
        ''')
        self.conn.commit()
        return self.conn, self.cursor
    
    def fechar_conexao(self):
        """Fecha a conexão com o banco de dados"""
        if self.conn:
            self.conn.close()


class ServicoUsuario:
    """Serviço para gerenciar operações de usuários"""
    
    def __init__(self, banco: BancoDados):
        self.banco = banco
    
    def cadastrar_usuario(self, nome: str, email: Optional[str] = None) -> Optional[Tuple]:
        """
        Cadastra um novo usuário no banco de dados.
        
        Args:
            nome: Nome do usuário (obrigatório)
            email: Email do usuário (opcional)
        
        Returns:
            Tupla com dados do usuário cadastrado ou None se erro
        
        Raises:
            ValueError: Se nome for None ou vazio
            sqlite3.IntegrityError: Se email já existir
        """
        if not nome or nome.strip() == "":
            raise ValueError("Nome é obrigatório")
        
        conn, cursor = self.banco.conectar_banco()
        
        try:
            cursor.execute(
                'INSERT INTO usuarios (nome, email) VALUES (?, ?)', 
                (nome.strip(), email)
            )
            conn.commit()
            
            # Recuperar o usuário cadastrado
            cursor.execute(
                'SELECT id, nome, email, ativo FROM usuarios WHERE nome = ? AND email = ?', 
                (nome.strip(), email)
            )
            return cursor.fetchone()
        
        except sqlite3.IntegrityError as e:
            conn.rollback()
            raise sqlite3.IntegrityError(f"Email {email} já existe") from e
    
    def buscar_usuario(self, user_id: int) -> Optional[Tuple]:
        """
        Busca um usuário pelo ID.
        
        Args:
            user_id: ID do usuário
        
        Returns:
            Tupla com dados do usuário ou None se não encontrado
        """
        conn, cursor = self.banco.conectar_banco()
        cursor.execute(
            'SELECT id, nome, email, ativo FROM usuarios WHERE id = ?', 
            (user_id,)
        )
        return cursor.fetchone()
    
    def listar_usuarios_ativos(self) -> list:
        """
        Lista todos os usuários ativos.
        
        Returns:
            Lista de tuplas com dados dos usuários ativos
        """
        conn, cursor = self.banco.conectar_banco()
        cursor.execute(
            'SELECT id, nome, email, ativo FROM usuarios WHERE ativo = 1'
        )
        return cursor.fetchall()
    
    def desativar_usuario(self, user_id: int) -> bool:
        """
        Desativa um usuário (soft delete).
        
        Args:
            user_id: ID do usuário
        
        Returns:
            True se usuário foi desativado, False se não encontrado
        """
        conn, cursor = self.banco.conectar_banco()
        cursor.execute(
            'UPDATE usuarios SET ativo = 0 WHERE id = ?', 
            (user_id,)
        )
        conn.commit()
        return cursor.rowcount > 0


class ApiClient:
    """Cliente para integração com APIs externas"""
    
    @staticmethod
    def buscar_usuario_externo(user_id: int) -> Dict[str, Any]:
        """
        Busca dados de usuário em API externa (JSONPlaceholder).
        
        Args:
            user_id: ID do usuário na API externa
        
        Returns:
            Dicionário com dados do usuário
        
        Raises:
            requests.RequestException: Se houver erro na requisição
        """
        url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.json()
        
        except requests.RequestException as e:
            raise requests.RequestException(f"Erro ao buscar usuário {user_id}: {str(e)}") from e
    
    @staticmethod
    def criar_post_externo(user_id: int, titulo: str, corpo: str) -> Dict[str, Any]:
        """
        Cria um post em API externa.
        
        Args:
            user_id: ID do usuário
            titulo: Título do post
            corpo: Corpo do post
        
        Returns:
            Dicionário com dados do post criado
        """
        url = "https://jsonplaceholder.typicode.com/posts"
        
        data = {
            "userId": user_id,
            "title": titulo,
            "body": corpo
        }
        
        try:
            response = requests.post(url, json=data, timeout=10)
            response.raise_for_status()
            return response.json()
        
        except requests.RequestException as e:
            raise requests.RequestException(f"Erro ao criar post: {str(e)}") from e