from eras.base_era import BaseEra

class RomeEra(BaseEra):
    def __init__(self):
        super().__init__("Roma Antiga", 3)
        self.currency_names = {"primary": "Denários", "secondary": "Sestércios"}
        self.next_era_cost = 250000  # Custo para próxima era
        
        # Inicializa itens da loja como propriedade da instância
        self._shop_items = {
            "gladio": {
                "name": "Gládio Romano",
                "base_price_atual": 30,
                "base_price_bonus": 0,
                "current_price_atual": 30,
                "current_price_bonus": 0,
                "owned": 0,
                "max_owned": 15,
                "atual_per_second": 0.6,
                "description": "Espada dos legionários\n+0.6 denários/seg",
                "image_key": "gladio",
                "unlocked": True,
                "background_element": "weapon_forges"
            },
            "aqueduto": {
                "name": "Aqueduto",
                "base_price_atual": 80,
                "base_price_bonus": 0,
                "current_price_atual": 80,
                "current_price_bonus": 0,
                "owned": 0,
                "max_owned": 12,
                "atual_per_second": 1.4,
                "description": "Engenharia romana avançada\n+1.4 denários/seg",
                "image_key": "aqueduto",
                "unlocked": False,
                "unlock_requirement": 100,  # Precisa ter acumulado 100 denários
                "background_element": "aqueducts"
            },
            "legiao": {
                "name": "Legião",
                "base_price_atual": 200,
                "base_price_bonus": 0,
                "current_price_atual": 200,
                "current_price_bonus": 0,
                "owned": 0,
                "max_owned": 10,
                "atual_per_second": 3.2,
                "description": "Força militar romana\n+3.2 denários/seg",
                "image_key": "legiao",
                "unlocked": False,
                "unlock_requirement": 300,  # Precisa ter acumulado 300 denários
                "background_element": "legion_camps"
            },
            "senador": {
                "name": "Senador",
                "base_price_atual": 600,
                "base_price_bonus": 1,
                "current_price_atual": 600,
                "current_price_bonus": 1,
                "owned": 0,
                "max_owned": 8,
                "atual_per_second": 8.0,
                "description": "Político influente\n+8.0 denários/seg",
                "image_key": "senador",
                "unlocked": False,
                "unlock_requirement": 600,  # Precisa ter acumulado 600 denários
                "background_element": "senate_houses"
            },
            "coliseu": {
                "name": "Coliseu",
                "base_price_atual": 1800,
                "base_price_bonus": 2,
                "current_price_atual": 1800,
                "current_price_bonus": 2,
                "owned": 0,
                "max_owned": 4,
                "atual_per_second": 25.0,
                "description": "Arena majestosa dos gladiadores\n+25.0 denários/seg",
                "image_key": "coliseu",
                "unlocked": False,
                "unlock_requirement": 1500,  # Precisa ter acumulado 1500 denários
                "background_element": "coliseums"
            },
            "cesar": {
                "name": "Júlio César",
                "base_price_atual": 6000,
                "base_price_bonus": 4,
                "current_price_atual": 6000,
                "current_price_bonus": 4,
                "owned": 0,
                "max_owned": 2,
                "atual_per_second": 70.0,
                "description": "O grande imperador romano\n+70.0 denários/seg",
                "image_key": "cesar",
                "unlocked": False,
                "unlock_requirement": 4000,  # Precisa ter acumulado 4000 denários
                "background_element": "imperial_palaces"
            }
        }
        
    def get_shop_items(self):
        return self._shop_items
    
    def get_random_events(self):
        return [
            {
                "name": "Vitória nas Gálias",
                "description": "As legiões trouxeram riquezas das conquistas!",
                "severity": "positive"
            },
            {
                "name": "Invasão Bárbara",
                "description": "Bárbaros atacaram as fronteiras do império!",
                "severity": "medium"
            },
            {
                "name": "Revolta de Escravos",
                "description": "Uma revolta de escravos prejudicou a produção!",
                "severity": "medium"
            },
            {
                "name": "Triunfo no Coliseu",
                "description": "Os jogos gladiatoriais atraíram multidões!",
                "severity": "positive"
            }
        ]
    
    def get_image_paths(self):
        return {
            "background": "./assets/images/rome/background.png",
            "bone": "./assets/images/rome/denario.png",  # Moeda principal
            "pernil": "./assets/images/rome/sestertius.png",  # Moeda secundária
            "items": {
                "gladio": "./assets/images/rome/gladio.png",
                "aqueduto": "./assets/images/rome/aqueduto.png",
                "legiao": "./assets/images/rome/legiao.png",
                "senador": "./assets/images/rome/senador.png",
                "coliseu": "./assets/images/rome/coliseu.png",
                "cesar": "./assets/images/rome/cesar.png"
            }
        }
    
    def get_roulette_segments(self):
        """Retorna segmentos da roleta personalizados para Roma"""
        return [
            {
                "name": "Bênção de Júpiter",
                "short_name": "Júpiter+",
                "description": f"Júpiter abençoou o império! +50% {self.currency_names['primary']}!",
                "good": True
            },
            {
                "name": "Conquista Militar",
                "short_name": "Conquista+", 
                "description": f"Suas legiões conquistaram novos territórios! +150 {self.currency_names['primary']}!",
                "good": True
            },
            {
                "name": "Tesouro Imperial",
                "short_name": "Tesouro+",
                "description": f"Descobriu tesouros imperiais! +3 {self.currency_names['secondary']}!",
                "good": True
            },
            {
                "name": "Invasão Bárbara",
                "short_name": "Bárbaros-",
                "description": "Bárbaros saquearam as fronteiras! -30% produção!",
                "good": False
            },
            {
                "name": "Revolta de Escravos",
                "short_name": "Revolta-",
                "description": f"Escravos se rebelaram! -80 {self.currency_names['primary']}!",
                "good": False
            },
            {
                "name": "Conspiração Senatorial",
                "short_name": "Conspiração-",
                "description": "Senadores conspiram contra você! -25% produção!",
                "good": False
            }
        ]