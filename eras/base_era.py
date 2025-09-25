from abc import ABC, abstractmethod

class BaseEra(ABC):
    def __init__(self, name, era_number):
        self.name = name
        self.era_number = era_number
        self.currency_names = {"primary": "Ossos", "secondary": "Pernis"}
        self.next_era_cost = 50000
        
    @abstractmethod
    def get_shop_items(self):
        """Retorna os itens da loja para esta era"""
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
        """Retorna segmentos da roleta (padrão para todas as eras)"""
        return [
            {
                "name": "Chuva de Recursos",
                "short_name": "Recursos+",
                "description": f"Ganhou 50% mais {self.currency_names['primary']}!",
                "good": True
            },
            # ... outros segmentos padrão
        ]