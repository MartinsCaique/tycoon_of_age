"""
Módulo de Eras - Ponto central para configuração e ordem das eras.
"""

# 1. Importe a classe de configuração de cada era
from .prehistoric.era_config import PrehistoricEra
from .egypt.era_config import EgyptEra
# Placeholder para a futura Era de Roma
# from .rome.era_config import RomeEra 

# 2. Defina a ordem de progressão em uma lista
# Adicionar uma nova era ao jogo será tão simples quanto adicionar a classe dela a esta lista.
ERA_ORDER = [
    PrehistoricEra,
    EgyptEra,
    # RomeEra, # <- Quando a Era de Roma estiver pronta, basta descomentar
    # FuturaEra1,
    # FuturaEra2,
]

# 3. (Opcional) Função helper para acessar configs
def get_era_config(era_number):
    """Retorna a classe de configuração da era pelo seu número (começando em 1)."""
    if 1 <= era_number <= len(ERA_ORDER):
        return ERA_ORDER[era_number - 1]
    return None