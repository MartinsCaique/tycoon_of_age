import time
import random
from eras import ERA_ORDER # Importa a lista central
from utils.image_loader import ImageLoader

class GameState:
    def __init__(self, event_system=None):
        self.event_system = event_system
        self.running = True
        self.current_screen = "intro"
        
        # --- LÓGICA ABSTRATA DE ERA ---
        self.current_era_index = 0
        self.current_era = ERA_ORDER[self.current_era_index]()
        
        # --- SISTEMA DE RECURSOS DINÂMICO ---
        self.resources = {}
        self._initialize_resources() # Inicializa os recursos da primeira era

        self.total_bones_collected = 0 # Mantemos este para unlocks da primeira era
        self.bones_per_click = 1
        self.auto_bones_per_second = 0
        
        # ... (resto do seu __init__ continua como antes) ...
        self.load_era_resources()

        self.last_auto_collection = time.time()
        self.last_pernil_gift = time.time()
        self.pernil_gift_interval = random.randint(15, 30)

        self.bones = 0
        self.pernil = 0
        self.total_bones_collected = 0  # Total de ossos coletados desde o início
        self.bones_per_click = 1
        self.auto_bones_per_second = 0

        self.can_advance_era = False

    def _initialize_resources(self):
        """Limpa e inicializa os recursos para a era atual."""
        self.resources.clear()
        # Adiciona as moedas primária e secundária da era atual
        primary_currency = self.current_era.currency_names.get("primary", "").lower()
        secondary_currency = self.current_era.currency_names.get("secondary", "").lower()
        
        if primary_currency:
            self.resources[primary_currency] = 0
        if secondary_currency:
            self.resources[secondary_currency] = 0
        # Adiciona moedas de eras anteriores para compatibilidade, se necessário
        self.resources.setdefault('ossos', 0)
        self.resources.setdefault('pernil', 0)

    def get_resource(self, name):
        """Obtém a quantidade de um recurso pelo nome."""
        return self.resources.get(name.lower(), 0)

    def add_resource(self, name, amount):
        """Adiciona uma quantidade a um recurso."""
        name_lower = name.lower()
        self.resources[name_lower] = self.resources.get(name_lower, 0) + amount
        # Para compatibilidade com o sistema de unlock da pré-história
        if name_lower == 'ossos':
            self.total_bones_collected += amount

    def advance_to_next_era(self):
        """Avança para a próxima era."""
        next_era_index = self.current_era_index + 1
        if next_era_index < len(ERA_ORDER):
            self.current_era_index = next_era_index
            self.current_era = ERA_ORDER[self.current_era_index]()
            self._initialize_resources()
            self.auto_bones_per_second = 0 # Resetar produção
            self.load_era_resources()
            return True
        return False
        
    # ATENÇÃO: Substitua referências diretas como self.bones e self.pernil
    # por self.get_resource('ossos') e self.add_resource('ossos', amount)
    # Por exemplo, em add_bones:
    def add_bones(self, amount):
        """Método antigo, agora usa o novo sistema de recursos."""
        self.add_resource('ossos', amount)
        print(f"💀 Ossos: +{amount} | Total: {self.total_bones_collected}")
        self.check_item_unlocks()
        
    # O resto da classe continua igual...
    def load_era_resources(self):
        """Carrega recursos específicos da era atual"""
        image_loader = ImageLoader()
        self.background = image_loader.load_background(self.current_era)
        self.bone_image = image_loader.load_resource_image("bone", self.current_era)
        self.pernil_image = image_loader.load_resource_image("pernil", self.current_era)
        self.shop_item_images = image_loader.load_shop_items(self.current_era)
    
    def apply_production_boost(self, boost_amount, duration):
        """Aplica um boost temporário na produção"""
        self.production_boost = boost_amount
        self.production_boost_end_time = time.time() + duration
    
    def apply_production_debuff(self, debuff_amount, duration):
        """Aplica um debuff temporário na produção"""
        self.production_debuff = debuff_amount
        self.production_debuff_end_time = time.time() + duration
    
    def get_current_production_multiplier(self):
        """Retorna o multiplicador atual de produção considerando boosts/debuffs"""
        current_time = time.time()
        multiplier = 1.0
        
        # Aplicar boost se ainda estiver ativo
        if current_time < self.production_boost_end_time:
            multiplier += self.production_boost
        else:
            self.production_boost = 0
            
        # Aplicar debuff se ainda estiver ativo  
        if current_time < self.production_debuff_end_time:
            multiplier -= self.production_debuff
        else:
            self.production_debuff = 0
            
        return max(0.1, multiplier)  # Mínimo de 10% de produção
    
    def check_item_unlocks(self):
        """Verifica e desbloqueia itens baseado no total de ossos coletados"""
        shop_items = self.current_era.get_shop_items()
        
        for item_key, item in shop_items.items():
            if not item.get("unlocked", False):
                unlock_requirement = item.get("unlock_requirement", 0)
                if self.total_bones_collected >= unlock_requirement:
                    item["unlocked"] = True
                    print(f"🔓 Item desbloqueado: {item_key} (necessário: {unlock_requirement}, atual: {self.total_bones_collected})")
                    # Publicar evento de item desbloqueado
                    if self.event_system:
                        self.event_system.publish("item_unlocked", {"item": item_key})