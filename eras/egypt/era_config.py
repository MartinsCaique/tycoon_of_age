from eras.base_era import BaseEra

class EgyptEra(BaseEra):
    def __init__(self):
        super().__init__("Egito Antigo", 2)
        self.currency_names = {"primary": "Trigo", "secondary": "Ouro"}
        self.next_era_cost = 150000  # Custo para próxima era (Roma)
        
        # Inicializa itens da loja como propriedade da instância
        self._shop_items = {
            "sal": {
                "name": "Sal",
                "base_price_atual": 20,
                "base_price_bonus": 0,
                "current_price_atual": 20,
                "current_price_bonus": 0,
                "owned": 0,
                "max_owned": 15,
                "atual_per_second": 0.4,
                "description": "Sal preserva alimentos\n+0.4 trigo/seg",
                "image_key": "sal",
                "unlocked": True,
                "background_element": "salt_mines"
            },
            "camelo": {
                "name": "Camelo",
                "base_price_atual": 60,
                "base_price_bonus": 0,
                "current_price_atual": 60,
                "current_price_bonus": 0,
                "owned": 0,
                "max_owned": 12,
                "atual_per_second": 1.0,
                "description": "Transporte pelo deserto\n+1.0 trigo/seg",
                "image_key": "camelo",
                "unlocked": False,
                "unlock_requirement": 75,  # Precisa ter acumulado 75 trigo
                "background_element": "camel_caravans"
            },
            "mumia": {
                "name": "Múmia",
                "base_price_atual": 150,
                "base_price_bonus": 0,
                "current_price_atual": 150,
                "current_price_bonus": 0,
                "owned": 0,
                "max_owned": 10,
                "atual_per_second": 2.5,
                "description": "Artefato sagrado valioso\n+2.5 trigo/seg",
                "image_key": "mumia",
                "unlocked": False,
                "unlock_requirement": 200,  # Precisa ter acumulado 200 trigo
                "background_element": "mummy_tombs"
            },
            "piramide": {
                "name": "Pirâmide",
                "base_price_atual": 450,
                "base_price_bonus": 0,
                "current_price_atual": 450,
                "current_price_bonus": 0,
                "owned": 0,
                "max_owned": 8,
                "atual_per_second": 6.0,
                "description": "Monumento majestoso\n+6.0 trigo/seg",
                "image_key": "piramide",
                "unlocked": False,
                "unlock_requirement": 400,  # Precisa ter acumulado 400 trigo
                "background_element": "pyramids"
            },
            "cleopatra": {
                "name": "Cleópatra",
                "base_price_atual": 1200,
                "base_price_bonus": 1,
                "current_price_atual": 1200,
                "current_price_bonus": 1,
                "owned": 0,
                "max_owned": 4,
                "atual_per_second": 18.0,
                "description": "A rainha do Egito\n+18.0 trigo/seg",
                "image_key": "cleopatra",
                "unlocked": False,
                "unlock_requirement": 1000,  # Precisa ter acumulado 1000 trigo
                "background_element": "royal_palaces"
            },
            "anubis": {
                "name": "Anúbis",
                "base_price_atual": 4500,
                "base_price_bonus": 3,
                "current_price_atual": 4500,
                "current_price_bonus": 3,
                "owned": 0,
                "max_owned": 2,
                "atual_per_second": 50.0,
                "description": "Deus dos mortos protetor\n+50.0 trigo/seg",
                "image_key": "anubis",
                "unlocked": False,
                "unlock_requirement": 2500,  # Precisa ter acumulado 2500 trigo
                "background_element": "anubis_statues"
            }
        }
        
    def get_shop_items(self):
        return self._shop_items
    
    def get_random_events(self):
        return [
            {
                "name": "Cheia do Nilo",
                "description": "O Nilo trouxe fertilidade às terras!",
                "severity": "positive"
            },
            {
                "name": "Invasão de Gafanhotos",
                "description": "Gafanhotos devastaram as plantações!",
                "severity": "medium"
            },
            {
                "name": "Tempestade de Areia",
                "description": "Uma tempestade de areia danificou as estruturas!",
                "severity": "medium"
            },
            {
                "name": "Descoberta de Tumba",
                "description": "Arqueólogos encontraram tesouros antigos!",
                "severity": "positive"
            }
        ]
    
    def get_image_paths(self):
        return {
            "background": "./assets/images/egypt/background.png",
            "bone": "./assets/images/egypt/trigo.png",  # Moeda principal
            "pernil": "./assets/images/egypt/ouro.png",  # Moeda secundária
            "items": {
                "sal": "./assets/images/egypt/sal.png",
                "camelo": "./assets/images/egypt/camelo.png",
                "mumia": "./assets/images/egypt/mumia.png",
                "piramide": "./assets/images/egypt/piramide.png",
                "cleopatra": "./assets/images/egypt/cleopatra.png",
                "anubis": "./assets/images/egypt/anubis.png"
            }
        }
    
    def get_roulette_segments(self):
        """Retorna segmentos da roleta personalizados para o Egito"""
        return [
            {
                "name": "Bênção de Rá",
                "short_name": "Rá+",
                "description": f"Rá abençoou suas colheitas! +50% {self.currency_names['primary']}!",
                "good": True
            },
            {
                "name": "Cheia do Nilo",
                "short_name": "Nilo+", 
                "description": f"O Nilo fertilizou a terra! +100 {self.currency_names['primary']}!",
                "good": True
            },
            {
                "name": "Tesouro Faraônico",
                "short_name": "Tesouro+",
                "description": f"Encontrou ouro dos faraós! +2 {self.currency_names['secondary']}!",
                "good": True
            },
            {
                "name": "Tempestade de Areia",
                "short_name": "Areia-",
                "description": "Tempestade destruiu estruturas! -25% produção!",
                "good": False
            },
            {
                "name": "Praga de Gafanhotos",
                "short_name": "Gafanhotos-",
                "description": f"Gafanhotos devoraram as plantações! -50 {self.currency_names['primary']}!",
                "good": False
            },
            {
                "name": "Maldição Faraônica",
                "short_name": "Maldição-",
                "description": "A maldição dos faraós te aflige! -30% produção!",
                "good": False
            }
        ]