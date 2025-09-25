"""
Módulo da Era Pré-Histórica
Contém todas as configurações, itens, eventos e elementos visuais específicos desta era.
"""

from .era_config import PrehistoricEra
from .events import PrehistoricEvents  
from .items import PrehistoricItems
from .background import PrehistoricBackground

__all__ = [
    'PrehistoricEra',
    'PrehistoricEvents', 
    'PrehistoricItems',
    'PrehistoricBackground'
]

# Metadados da era
ERA_INFO = {
    "name": "Pré-História",
    "era_number": 1,
    "description": "A era dos dinossauros, caçadores e primeiras ferramentas",
    "primary_currency": "Ossos",
    "secondary_currency": "Pernis", 
    "theme_color": (139, 69, 19),  # Marrom terra
    "unlock_cost": 0,  # Era inicial, sem custo
    "progression_target": 50000,  # Meta para avançar para próxima era
    "difficulty_modifier": 1.0  # Dificuldade base
}