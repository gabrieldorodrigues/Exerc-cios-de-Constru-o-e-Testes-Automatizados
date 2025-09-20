import pytest
from calculadora import soma, subtracao


class TestSoma:
    """Testes para a função soma"""
    
    def test_soma_positivos(self):
        """Testa soma de números positivos"""
        assert soma(2, 3) == 5
        assert soma(10, 15) == 25
    
    def test_soma_negativos(self):
        """Testa soma de números negativos"""
        assert soma(-1, -1) == -2
        assert soma(-5, -3) == -8
    
    def test_soma_zero(self):
        """Testa soma com zero"""
        assert soma(0, 5) == 5
        assert soma(7, 0) == 7
        assert soma(0, 0) == 0
    
    def test_soma_positivo_negativo(self):
        """Testa soma de número positivo com negativo"""
        assert soma(5, -3) == 2
        assert soma(-10, 15) == 5
    
    def test_soma_decimais(self):
        """Testa soma de números decimais"""
        assert soma(2.5, 3.5) == 6.0
        assert soma(1.1, 2.2) == pytest.approx(3.3)
    
    def test_soma_numeros_grandes(self):
        """Testa soma de números grandes (caso extremo)"""
        assert soma(1e10, 1e10) == 2e10
        assert soma(1000000, 2000000) == 3000000
    
    def test_soma_invalida(self):
        """Testa entradas inválidas para soma"""
        with pytest.raises(ValueError, match="Entradas devem ser números"):
            soma("a", 2)
        
        with pytest.raises(ValueError, match="Entradas devem ser números"):
            soma(2, "b")
        
        with pytest.raises(ValueError, match="Entradas devem ser números"):
            soma("x", "y")
        
        with pytest.raises(ValueError, match="Entradas devem ser números"):
            soma(None, 5)
        
        with pytest.raises(ValueError, match="Entradas devem ser números"):
            soma([], 5)


class TestSubtracao:
    """Testes para a função subtração"""
    
    def test_subtracao_positivos(self):
        """Testa subtração de números positivos"""
        assert subtracao(5, 3) == 2
        assert subtracao(10, 4) == 6
    
    def test_subtracao_negativos(self):
        """Testa subtração de números negativos"""
        assert subtracao(-1, -3) == 2
        assert subtracao(-5, -2) == -3
    
    def test_subtracao_zero(self):
        """Testa subtração com zero"""
        assert subtracao(5, 0) == 5
        assert subtracao(0, 5) == -5
        assert subtracao(0, 0) == 0
    
    def test_subtracao_decimais(self):
        """Testa subtração de números decimais"""
        assert subtracao(5.5, 2.5) == 3.0
        assert subtracao(3.7, 1.2) == pytest.approx(2.5)
    
    def test_subtracao_invalida(self):
        """Testa entradas inválidas para subtração"""
        with pytest.raises(ValueError, match="Entradas devem ser números"):
            subtracao("a", 2)
        
        with pytest.raises(ValueError, match="Entradas devem ser números"):
            subtracao(2, "b")