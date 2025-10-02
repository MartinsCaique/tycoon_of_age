from abc import ABC, abstractmethod

class BaseEra(ABC):
    def __init__(self, name, era_number):
        self.name = name
        self.era_number = era_number
        self.currency_names = {"primary": "ossos", "secondary": "pernil"}
        self.next_era_cost = 10  # padrão, pode ser sobrescrito por cada era
        
    @abstractmethod
    def get_shop_items(self):
        """Retorna os itens da loja desta era"""
        pass
    
    @abstractmethod
    def get_random_events(self):
        """Retorna os eventos aleatórios desta era"""
        pass
    
    @abstractmethod
    def get_image_paths(self):
        """Retorna os caminhos das imagens desta era"""
        pass
    
    def get_roulette_segments(self):
        """Retorna segmentos da roleta (padrão)"""
        return [
            {
                "name": "Chuva de Recursos",
                "short_name": "Recursos+",
                "description": f"Ganhou 50% mais {self.currency_names['primary']}!",
                "good": True
            },
        ]
    
    def can_advance_to_next_era(self, game_state=None):
        """Verifica se pode avançar para a próxima era"""
        if game_state is None:
            return False
        primary = self.currency_names.get("primary", "").lower()
        return game_state.resources.get(primary, 0) >= self.next_era_cost
