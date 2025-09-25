"""
Módulo da Era do Egito Antigo
Contém todas as configurações, itens, eventos e elementos visuais específicos desta era.
"""

from .era_config import EgyptEra
from .events import EgyptEvents  
from .items import EgyptItems
from .background import EgyptBackground

__all__ = [
    'EgyptEra',
    'EgyptEvents', 
    'EgyptItems',
    'EgyptBackground'
]

# Metadados da era
ERA_INFO = {
    "name": "Egito Antigo",
    "era_number": 2,
    "description": "A era das pirâmides, faraós e mistérios do deserto",
    "primary_currency": "Trigo",
    "secondary_currency": "Ouro",
    "theme_color": (255, 215, 0),  # Dourado
    "unlock_cost": 50000,  # Custo para desbloquear esta era (em ossos da era anterior)
    "progression_target": 150000,  # Meta para avançar para próxima era
    "difficulty_modifier": 1.2  # Multiplicador de dificuldade
}