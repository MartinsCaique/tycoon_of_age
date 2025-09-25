import random

class ShopSystem:
    def __init__(self, game_state, audio_system=None):
        self.game_state = game_state
        self.audio_system = audio_system
    
    def update(self):
        """Atualiza o sistema de loja"""
        self.update_shop_scroll_limits()
        self.check_era_advancement()

    def can_afford_item(self, item_key, item):
        """Verifica se o jogador pode comprar um item (lógica genérica)."""
        # 1. Checa se o item está desbloqueado e se não atingiu o máximo
        is_unlocked = item.get("unlocked", True) # Default para True se não houver requisito
        if not is_unlocked:
            unlock_requirement = item.get("unlock_requirement", 0)
            if self.game_state.total_bones_collected >= unlock_requirement:
                item["unlocked"] = True
                is_unlocked = True
        
        if not is_unlocked or item["owned"] >= item.get("max_owned", float('inf')):
            return False
            
        # 2. Obtém os nomes das moedas da era atual
        primary_currency = self.game_state.current_era.currency_names["primary"].lower()
        secondary_currency = self.game_state.current_era.currency_names["secondary"].lower()
        
        # 3. Verifica se o jogador tem recursos suficientes usando os nomes genéricos
        price_primary = item.get("current_price_atual", 0)
        if self.game_state.get_resource(primary_currency) < price_primary:
            return False

        price_secondary = item.get("current_price_bonus", 0)
        if self.game_state.get_resource(secondary_currency) < price_secondary:
            return False

        return True

    def purchase_item(self, item_key):
        """Compra um item da loja (lógica genérica)."""
        shop_items = self.game_state.current_era.get_shop_items()
        if item_key not in shop_items:
            return False
            
        item = shop_items[item_key]
        
        if not self.can_afford_item(item_key, item):
            return False
        
        # Deduz recursos dinamicamente
        primary_currency = self.game_state.current_era.currency_names["primary"].lower()
        secondary_currency = self.game_state.current_era.currency_names["secondary"].lower()
        
        self.game_state.add_resource(primary_currency, -item.get("current_price_atual", 0))
        self.game_state.add_resource(secondary_currency, -item.get("current_price_bonus", 0))
        
        item["owned"] += 1
        
        # Aumenta produção automática (precisará de mais refatoração no futuro)
        # Por enquanto, mantemos o fallback para "bones_per_second"
        production_bonus = item.get("production_bonus", item.get("bones_per_second", 0))
        self.game_state.auto_bones_per_second += production_bonus
        
        # Adiciona elemento visual ao background
        background_element = item.get("background_element")
        if background_element:
            self.add_background_element(background_element, item_key)
        
        if self.audio_system:
            self.audio_system.play_sfx("prehistoric", "purchase")
        
        # Atualiza preço
        item["current_price_atual"] = int(item.get("current_price_atual", 0) * 1.4)
        if item.get("current_price_bonus", 0) > 0:
            item["current_price_bonus"] = int(item.get("current_price_bonus", 0) * 1.4)
        
        return True

    # O resto da classe (add_background_element, etc.) continua igual...
    def add_background_element(self, element_type, item_key):
        """Adiciona um elemento visual ao background"""
        if not hasattr(self.game_state, 'background_elements'):
            self.game_state.background_elements = {}
        
        # Se já existe este tipo de elemento, apenas incrementa o contador
        if element_type in self.game_state.background_elements:
            # Procura por um elemento existente do mesmo tipo
            for element in self.game_state.background_elements[element_type]:
                element["count"] = element.get("count", 1) + 1
                return
        
        # Se não existe, cria um novo elemento
        if element_type not in self.game_state.background_elements:
            self.game_state.background_elements[element_type] = []
        
        # Posições específicas baseadas no tipo de elemento
        pos = self.get_element_position(element_type)
        scale = random.uniform(0.8, 1.2)
        
        element = {
            "pos": pos, 
            "scale": scale,
            "animation_offset": 0,
            "count": 1  # Começa com contador 1
        }
        
        self.game_state.background_elements[element_type].append(element)
    
    def get_element_position(self, element_type):
        """Retorna posição específica para cada tipo de elemento"""
        from utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT
        
        positions = {
            "rocks": [(120, 200), (240, 220), (80, 280), (300, 250)],
            "fishing_spots": [(70, 300), (90, 350), (110, 400), (130, 450)],
            "cut_trees": [(250, 150), (280, 200), (300, 250), (270, 300)],
            "workers": [(100, 150), (250, 180), (150, 250), (200, 320)],
            "caves": [(80, 450), (280, 470), (180, 400), (120, 520)],
            "diplodocos": [(180, 250), (200, 350)],
            "t_rex": [(180, 300)]
        }
        
        if element_type in positions:
            current_count = len(self.game_state.background_elements.get(element_type, []))
            available_positions = positions[element_type]
            
            if current_count < len(available_positions):
                return available_positions[current_count]
        
        # Posição aleatória se não há posição específica
        return (random.randint(60, SCREEN_WIDTH-60), 
                random.randint(150, SCREEN_HEIGHT-100))
    
    def check_era_advancement(self):
        """Verifica se o jogador pode avançar para a próxima era"""
        shop_items = self.game_state.current_era.get_shop_items()
        all_maxed = all(item["owned"] >= item.get("max_owned", float('inf'))
                       for item in shop_items.values() 
                       if item.get("unlocked", True))
        
        self.game_state.can_advance_era = all_maxed
        return all_maxed
    
    def update_shop_scroll_limits(self):
        """Atualiza os limites de scroll da loja"""
        from utils.constants import SCREEN_HEIGHT
        
        shop_items = self.game_state.current_era.get_shop_items()
        total_items = len(shop_items)
        item_height = 85
        visible_height = SCREEN_HEIGHT - 200
        
        total_content_height = total_items * item_height
        if total_content_height > visible_height:
            self.game_state.max_shop_scroll = -(total_content_height - visible_height)
        else:
            self.game_state.max_shop_scroll = 0