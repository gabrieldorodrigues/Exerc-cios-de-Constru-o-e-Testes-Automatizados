def soma(a, b):
    """
    Função que realiza a soma de dois números.
    
    Args:
        a: Primeiro número (int ou float)
        b: Segundo número (int ou float)
    
    Returns:
        A soma de a e b
    
    Raises:
        ValueError: Se as entradas não forem números
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("Entradas devem ser números")
    return a + b


def subtracao(a, b):
    """
    Função que realiza a subtração de dois números.
    
    Args:
        a: Primeiro número (int ou float)
        b: Segundo número (int ou float)
    
    Returns:
        A subtração de a e b
    
    Raises:
        ValueError: Se as entradas não forem números
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("Entradas devem ser números")
    return a - b