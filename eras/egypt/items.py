"""
Definições dos itens da era do Egito Antigo
"""

class EgyptItems:
    def __init__(self):
        self.items = {
            "sal": {
                "id": "sal",
                "name": "Sal",
                "description": "O sal é essencial para preservar alimentos no deserto. Permite comércio mais eficiente.",
                "lore": "No antigo Egito, o sal era tão valioso quanto o ouro, usado para mumificar e preservar.",
                "rarity": "common",
                "production_bonus": 0.4,
                "visual_effects": {
                    "particle_color": (255, 255, 255),  # Branco como sal
                    "animation": "sparkle"
                }
            },
            
            "camelo": {
                "id": "camelo",
                "name": "Camelo",
                "description": "O navio do deserto. Permite transporte de mercadorias através das dunas.",
                "lore": "Camelos eram fundamentais para o comércio entre oásis e cidades do Egito.",
                "rarity": "common",
                "production_bonus": 1.0,
                "visual_effects": {
                    "particle_color": (139, 69, 19),  # Marrom como areia
                    "animation": "walk_cycle"
                }
            },
            
            "mumia": {
                "id": "mumia",
                "name": "Múmia",
                "description": "Artefato sagrado e misterioso. Atrai turistas e comerciantes curiosos.",
                "lore": "As múmias egípcias são símbolos da busca pela imortalidade dos faraós.",
                "rarity": "uncommon",
                "production_bonus": 2.5,
                "visual_effects": {
                    "particle_color": (255, 215, 0),  # Dourado místico
                    "animation": "mysterious_glow"
                }
            },
            
            "piramide": {
                "id": "piramide",
                "name": "Pirâmide",
                "description": "Monumento majestoso que demonstra poder e atrai riquezas de todo o mundo.",
                "lore": "As pirâmides são uma das Sete Maravilhas do Mundo Antigo, símbolos eterno do Egito.",
                "rarity": "rare",
                "production_bonus": 6.0,
                "visual_effects": {
                    "particle_color": (255, 215, 0),  # Dourado imperial
                    "animation": "monument_shine"
                }
            },
            
            "cleopatra": {
                "id": "cleopatra",
                "name": "Cleópatra",
                "description": "A lendária rainha do Egito. Sua presença multiplica dramaticamente os ganhos.",
                "lore": "Cleópatra VII, a última rainha do Egito, conhecida por sua inteligência e poder político.",
                "rarity": "epic",
                "production_bonus": 18.0,
                "visual_effects": {
                    "particle_color": (128, 0, 128),  # Roxo real
                    "animation": "royal_aura"
                }
            },
            
            "anubis": {
                "id": "anubis",
                "name": "Anúbis",
                "description": "O poderoso deus dos mortos. Protetor supremo que garante prosperidade eterna.",
                "lore": "Anúbis, o deus com cabeça de chacal, guardião dos mortos e guia para o além.",
                "rarity": "legendary",
                "production_bonus": 50.0,
                "visual_effects": {
                    "particle_color": (0, 0, 0),  # Preto místico
                    "animation": "divine_power"
                }
            }
        }
    
    def get_item(self, item_id):
        """Retorna informações detalhadas de um item específico"""
        return self.items.get(item_id)
    
    def get_all_items(self):
        """Retorna todos os itens disponíveis"""
        return self.items
    
    def get_items_by_rarity(self, rarity):
        """Retorna itens filtrados por raridade"""
        return {k: v for k, v in self.items.items() if v["rarity"] == rarity}
    
    def calculate_total_production(self, owned_items):
        """Calcula produção total baseada nos itens possuídos"""
        total = 0
        for item_id, quantity in owned_items.items():
            if item_id in self.items:
                bonus = self.items[item_id]["production_bonus"]
                total += bonus * quantity
        return total
    
    def get_item_unlock_text(self, item_id):
        """Retorna texto especial quando um item é desbloqueado"""
        unlock_texts = {
            "sal": "O sal do deserto agora flui em suas mãos!",
            "camelo": "Um camelo se juntou à sua caravana!",
            "mumia": "Os segredos dos mortos foram revelados!",
            "piramide": "Uma pirâmide majestosa se ergue em sua honra!",
            "cleopatra": "A grande rainha Cleópatra aceita seu império!",
            "anubis": "O deus Anúbis concede sua proteção divina!"
        }
        return unlock_texts.get(item_id, f"Você desbloqueou {item_id}!")
    
    def get_item_max_level_text(self, item_id):
        """Retorna texto quando um item atinge o nível máximo"""
        max_texts = {
            "sal": "Suas minas de sal dominam todo o deserto!",
            "camelo": "Sua caravana de camelos é lendária!",
            "mumia": "Você possui uma coleção completa de múmias sagradas!",
            "piramide": "Suas pirâmides rivalizam com as de Gizé!",
            "cleopatra": "Cleópatra governa ao seu lado como igual!",
            "anubis": "Anúbis considera você digno dos deuses!"
        }
        return max_texts.get(item_id, f"{item_id} atingiu o máximo!")
        
    def get_visual_config(self, item_id):
        """Retorna configurações visuais para um item"""
        if item_id in self.items:
            return self.items[item_id].get("visual_effects", {})
        return {}