"""
Módulo da Era Romana
Contém todas as configurações, itens, eventos e elementos visuais específicos desta era.
"""

from .era_config import RomeEra
from .events import RomeEvents  
from .items import RomeItems
from .background import RomeBackground

__all__ = [
    'RomeEra',
    'RomeEvents', 
    'RomeItems',
    'RomeBackground'
]

# Metadados da era
ERA_INFO = {
    "name": "Roma Antiga",
    "era_number": 3,
    "description": "A era das legiões, gladiadores e do maior império da antiguidade",
    "primary_currency": "Denários",
    "secondary_currency": "Sestércios",
    "theme_color": (220, 20, 60),  # Vermelho romano
    "unlock_cost": 150000,  # Custo para desbloquear esta era (em trigo da era anterior)
    "progression_target": 250000,  # Meta para avançar para próxima era
    "difficulty_modifier": 1.5,  # Multiplicador de dificuldade
    "historical_period": "753 a.C. - 476 d.C.",
    "key_achievements": [
        "Fundação de Roma (753 a.C.)",
        "República Romana (509 a.C.)",
        "Conquista das Gálias por César (58-50 a.C.)",
        "Império Romano (27 a.C.)",
        "Construção do Coliseu (72-80 d.C.)",
        "Queda do Império Romano do Ocidente (476 d.C.)"
    ],
    "famous_figures": [
        "Rômulo e Remo - Fundadores lendários de Roma",
        "Júlio César - General e ditador",
        "Augusto - Primeiro imperador romano",
        "Marco Aurélio - Imperador filósofo",
        "Trajano - Imperador das maiores conquistas"
    ],
    "cultural_elements": [
        "Direito Romano - Base do sistema jurídico ocidental",
        "Latim - Língua mãe das línguas românicas",
        "Arquitetura - Arcos, cúpulas e aquedutos",
        "Religião - Do politeísmo ao cristianismo",
        "Filosofia - Estoicismo e epicurismo"
    ]
}