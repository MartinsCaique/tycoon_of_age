from eras.base_era import BaseEra

class PrehistoricEra(BaseEra):
    def __init__(self):
        super().__init__("Pré-História", 1)
        self.currency_names = {"primary": "ossos", "secondary": "pernil"}
        self.next_era_cost = 10  # Ossos necessários para avançar

        # --- Itens da loja ---
        self._shop_items = {
            "pedra_lascada": {
                "name": "Pedra Lascada",
                "base_price_bones": 15,
                "base_price_pernil": 0,
                "current_price_bones": 15,
                "current_price_pernil": 0,
                "owned": 0,
                "max_owned": 15,
                "bones_per_second": 0.3,
                "description": "Ferramenta primitiva básica\n+0.3 ossos/seg",
                "image_key": "pedra_lascada",
                "unlocked": True,
                "background_element": "rocks"
            },
            "vara_pesca": {
                "name": "Vara de Pesca",
                "base_price_bones": 45,
                "base_price_pernil": 0,
                "current_price_bones": 45,
                "current_price_pernil": 0,
                "owned": 0,
                "max_owned": 12,
                "bones_per_second": 0.8,
                "description": "Pesca peixes no rio\n+0.8 ossos/seg",
                "image_key": "vara_pesca",
                "unlocked": False,
                "unlock_requirement": 50,
                "background_element": "fishing_spots"
            },
            "machado": {
                "name": "Machado de Pedra",
                "base_price_bones": 120,
                "base_price_pernil": 0,
                "current_price_bones": 120,
                "current_price_pernil": 0,
                "owned": 0,
                "max_owned": 10,
                "bones_per_second": 2.0,
                "description": "Corta madeira valiosa\n+2.0 ossos/seg",
                "image_key": "machado",
                "unlocked": False,
                "unlock_requirement": 150,
                "background_element": "cut_trees"
            },
            "trabalhador": {
                "name": "Trabalhador Tribal",
                "base_price_bones": 350,
                "base_price_pernil": 0,
                "current_price_bones": 350,
                "current_price_pernil": 0,
                "owned": 0,
                "max_owned": 8,
                "bones_per_second": 5.0,
                "description": "Caçador experiente\n+5.0 ossos/seg",
                "image_key": "trabalhador",
                "unlocked": False,
                "unlock_requirement": 300,
                "background_element": "workers"
            },
            "caverna": {
                "name": "Caverna Segura",
                "base_price_bones": 1000,
                "base_price_pernil": 1,
                "current_price_bones": 1000,
                "current_price_pernil": 1,
                "owned": 0,
                "max_owned": 4,
                "bones_per_second": 15.0,
                "description": "Abrigo que atrai recursos\n+15.0 ossos/seg",
                "image_key": "caverna",
                "unlocked": False,
                "unlock_requirement": 800,
                "background_element": "caves"
            },
            "diplodoco": {
                "name": "Dinossauro Diplodoco",
                "base_price_bones": 3500,
                "base_price_pernil": 3,
                "current_price_bones": 3500,
                "current_price_pernil": 3,
                "owned": 0,
                "max_owned": 2,
                "bones_per_second": 40.0,
                "description": "Gigante herbívoro domesticado\n+40.0 ossos/seg",
                "image_key": "diplodoco",
                "unlocked": False,
                "unlock_requirement": 2000,
                "background_element": "diplodocos"
            },
            "t_rex": {
                "name": "T-Rex Domesticado",
                "base_price_bones": 7500,
                "base_price_pernil": 5,
                "current_price_bones": 7500,
                "current_price_pernil": 5,
                "owned": 0,
                "max_owned": 1,
                "bones_per_second": 80.0,
                "description": "O REI dos dinossauros!\n+80.0 ossos/seg",
                "image_key": "t_rex",
                "unlocked": False,
                "unlock_requirement": 5000,
                "background_element": "t_rex"
            }
        }

    # ==== Métodos obrigatórios do BaseEra ====
    def get_shop_items(self):
        return self._shop_items

    def get_random_events(self):
        return [
            {
                "name": "Incêndio na Floresta",
                "description": "Um incêndio destruiu parte dos seus equipamentos!",
                "severity": "medium"
            },
            {
                "name": "Tempestade Violenta",
                "description": "Uma tempestade danificou suas armadilhas e tendas!",
                "severity": "medium"
            },
        ]

    def get_image_paths(self):
        return {
            "background": "./assets/images/prehistoric/background.png",
            "bone": "./assets/images/prehistoric/osso.png",
            "pernil": "./assets/images/prehistoric/pernil.png",
            "items": {
                "pedra_lascada": "./assets/images/prehistoric/pedra.png",
                "vara_pesca": "./assets/images/prehistoric/vara_pesca.png",
                "machado": "./assets/images/prehistoric/machado.png",
                "trabalhador": "./assets/images/prehistoric/cave_man.png",
                "caverna": "./assets/images/prehistoric/caverna.png",
                "diplodoco": "./assets/images/prehistoric/diplodoco.png",
                "t_rex": "./assets/images/prehistoric/t_rex.png"
            }
        }

    # ==== Avanço de era ====
    def can_advance_to_next_era(self, game_state):
        primary = self.currency_names.get("primary", "").lower()
        return game_state.resources.get(primary, 0) >= self.next_era_cost
