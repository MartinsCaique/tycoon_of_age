import time
import random
from eras.era_order import ERA_ORDER
from utils.image_loader import ImageLoader

class GameState:
    def __init__(self, event_system=None):
        self.event_system = event_system
        self.running = True
        self.current_screen = "intro"

        # --- LÓGICA DE ERA ---
        self.current_era_index = 0
        self.current_era = ERA_ORDER[self.current_era_index]()

        # --- RECURSOS ---
        self.resources = {}
        self._initialize_resources()
        self.bones = 0
        self.pernil = 0
        self.total_bones_collected = 0
        self.bones_per_click = 1
        self.auto_bones_per_second = 0

        # --- TIMERS ---
        self.last_auto_collection = time.time()
        self.last_pernil_gift = time.time()
        self.pernil_gift_interval = random.randint(15, 30)

        # --- BOOST / DEBUFF ---
        self.production_boost = 0
        self.production_boost_end_time = 0
        self.production_debuff = 0
        self.production_debuff_end_time = 0

        # --- EFEITOS VISUAIS ---
        self.floating_icons = []
        self.pernil_gifts = []
        self.background_elements = {}  # ← ADICIONE ESTA LINHA

        # --- AVANÇO DE ERA ---
        self.can_advance_era = False
        self._last_era_check = time.time()

        # --- UI ---
        self.ui_manager = None

        # --- Carrega imagens da era ---
        self.load_era_resources()

    def _initialize_resources(self):
        """Inicializa recursos da era atual"""
        self.resources.clear()
        primary_currency = self.current_era.currency_names.get("primary", "").lower()
        secondary_currency = self.current_era.currency_names.get("secondary", "").lower()
        if primary_currency:
            self.resources[primary_currency] = 0
        if secondary_currency:
            self.resources[secondary_currency] = 0
        self.resources.setdefault('ossos', 0)
        self.resources.setdefault('pernil', 0)

    # ----------------------------
    # RECURSOS
    # ----------------------------
    def get_resource(self, name):
        return self.resources.get(name.lower(), 0)

    def add_resource(self, name, amount):
        name_lower = name.lower()
        self.resources[name_lower] = self.resources.get(name_lower, 0) + amount
        if name_lower == 'ossos':
            self.total_bones_collected += amount
        if name_lower == 'ossos':
            self.bones += amount
        if name_lower == 'pernil':
            self.pernil += amount

    def add_bones(self, amount):
        """Adiciona ossos e checa unlocks / avanço de era"""
        self.add_resource('ossos', amount)
        print(f"💀 Ossos: +{amount} | Total: {self.total_bones_collected}")
        self.check_item_unlocks()
        self.try_advance_era()

    def add_pernil(self, amount):
        self.add_resource('pernil', amount)

    # ----------------------------
    # AVANÇO DE ERA
    # ----------------------------
    def check_era_completion(self):
        can_advance = self.current_era.can_advance_to_next_era(self)
        has_next_era = self.current_era_index + 1 < len(ERA_ORDER)
        return can_advance and has_next_era

    def try_advance_era(self):
        if self.check_era_completion():
            next_index = self.current_era_index + 1
            if next_index < len(ERA_ORDER):
                self.next_era_instance = ERA_ORDER[next_index]()
                if self.ui_manager:
                    self.ui_manager.change_screen("intro", next_era=self.next_era_instance)
                return True
            else:
                if self.ui_manager:
                    self.ui_manager.change_screen("ending")
        return False

    def advance_to_next_era(self):
        """Chamado pela IntroScreen ao clicar em 'Começar Jornada'."""
        if hasattr(self, "next_era_instance"):
            self.current_era_index += 1
            self.current_era = self.next_era_instance
            del self.next_era_instance

            # Reseta recursos da nova era
            self.bones = 0
            self.pernil = 0
            self.total_bones_collected = 0
            self._initialize_resources()
            
            # Limpa elementos visuais da era anterior
            self.background_elements = {}
            
            # Recarrega imagens da nova era
            self.load_era_resources()
            
            print(f"✨ Avançou para: {self.current_era.name}")

            # Volta para tela do jogo
            if self.ui_manager:
                self.ui_manager.change_screen("game")

    # ----------------------------
    # ITENS / DESBLOQUEIOS
    # ----------------------------
    def check_item_unlocks(self):
        shop_items = self.current_era.get_shop_items()
        newly_unlocked = []
        for item_key, item in shop_items.items():
            if not item.get("unlocked", False):
                unlock_requirement = item.get("unlock_requirement", 0)
                if self.total_bones_collected >= unlock_requirement:
                    item["unlocked"] = True
                    newly_unlocked.append(item_key)
                    print(f"🔓 Item desbloqueado: {item_key} (necessário: {unlock_requirement})")
                    if self.event_system:
                        self.event_system.publish("item_unlocked", {"item": item_key})
        if newly_unlocked:
            print(f"📦 {len(newly_unlocked)} novos itens desbloqueados!")

    def buy_item(self, item_key):
        shop_items = self.current_era.get_shop_items()
        if item_key not in shop_items:
            print(f"❌ Item {item_key} não existe")
            return False
        item = shop_items[item_key]
        if not item.get("unlocked", False):
            print(f"🔒 Item {item_key} ainda não foi desbloqueado")
            return False
        if item.get("bought", False):
            print(f"✅ Item {item_key} já foi comprado")
            return False
        price = item.get("price", item.get("base_price_bones", 0))
        currency = item.get("currency", "ossos").lower()
        if self.get_resource(currency) < price:
            print(f"💸 Recursos insuficientes para {item_key}: {price} {currency}")
            return False
        # Compra
        self.add_resource(currency, -price)
        item["bought"] = True
        self.apply_item_effect(item_key, item)
        print(f"🛍️ Item comprado: {item_key} por {price} {currency}")
        return True

    def apply_item_effect(self, item_key, item):
        effect = item.get("effect", {})
        if "auto_production" in effect:
            self.auto_bones_per_second += effect["auto_production"]
        if "click_bonus" in effect:
            self.bones_per_click += effect["click_bonus"]

    # ----------------------------
    # IMAGENS / VISUAL
    # ----------------------------
    def load_era_resources(self):
        loader = ImageLoader()
        self.background = loader.load_background(self.current_era)
        self.bone_image = loader.load_resource_image("bone", self.current_era)
        self.pernil_image = loader.load_resource_image("pernil", self.current_era)
        self.shop_item_images = loader.load_shop_items(self.current_era)

    # ----------------------------
    # BOOST / DEBUFF
    # ----------------------------
    def apply_production_boost(self, boost_amount, duration):
        self.production_boost = boost_amount
        self.production_boost_end_time = time.time() + duration

    def apply_production_debuff(self, debuff_amount, duration):
        self.production_debuff = debuff_amount
        self.production_debuff_end_time = time.time() + duration

    def get_current_production_multiplier(self):
        current_time = time.time()
        multiplier = 1.0
        if current_time < self.production_boost_end_time:
            multiplier += self.production_boost
        else:
            self.production_boost = 0
        if current_time < self.production_debuff_end_time:
            multiplier -= self.production_debuff
        else:
            self.production_debuff = 0
        return max(0.1, multiplier)

    # ----------------------------
    # LOOP DE ATUALIZAÇÃO
    # ----------------------------
    def update_game_logic(self):
        """Chamado no loop principal do jogo"""
        if time.time() - self._last_era_check > 5:
            self.try_advance_era()
            self._last_era_check = time.time()