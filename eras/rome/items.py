"""
Definições dos itens da era romana
"""

class RomeItems:
    def __init__(self):
        self.items = {
            "gladio": {
                "id": "gladio",
                "name": "Gládio Romano",
                "description": "A espada característica dos legionários romanos. Símbolo da disciplina militar.",
                "lore": "Com esta lâmina, Roma conquistou o mundo conhecido. Cada gládio carrega a honra da legião.",
                "rarity": "common",
                "production_bonus": 0.6,
                "visual_effects": {
                    "particle_color": (192, 192, 192),  # Prata metálica
                    "animation": "sword_slash"
                }
            },
            
            "aqueduto": {
                "id": "aqueduto",
                "name": "Aqueduto",
                "description": "Obra-prima da engenharia romana que transporta água através de grandes distâncias.",
                "lore": "Os aquedutos romanos são testemunhas da genialidade técnica que fez Roma prosperar.",
                "rarity": "common",
                "production_bonus": 1.4,
                "visual_effects": {
                    "particle_color": (30, 144, 255),  # Azul da água
                    "animation": "water_flow"
                }
            },
            
            "legiao": {
                "id": "legiao",
                "name": "Legião",
                "description": "A formação militar mais eficiente da antiguidade. Disciplina e tática romanas.",
                "lore": "Uma legião romana vale por três exércitos bárbaros. A disciplina é nossa maior arma.",
                "rarity": "uncommon",
                "production_bonus": 3.2,
                "visual_effects": {
                    "particle_color": (220, 20, 60),  # Vermelho imperial
                    "animation": "march_formation"
                }
            },
            
            "senador": {
                "id": "senador",
                "name": "Senador",
                "description": "Membro da classe governante romana. Influência política e riqueza concentradas.",
                "lore": "No Senado se decide o destino do império. Cada senador carrega o peso da República.",
                "rarity": "rare",
                "production_bonus": 8.0,
                "visual_effects": {
                    "particle_color": (128, 0, 128),  # Púrpura senatorial
                    "animation": "political_influence"
                }
            },
            
            "coliseu": {
                "id": "coliseu",
                "name": "Coliseu",
                "description": "O maior anfiteatro do mundo romano. Arena de gladiadores e espetáculos grandiosos.",
                "lore": "No Coliseu, a multidão decide entre vida e morte. Pão e circo mantêm o povo satisfeito.",
                "rarity": "epic",
                "production_bonus": 25.0,
                "visual_effects": {
                    "particle_color": (255, 215, 0),  # Dourado majestoso
                    "animation": "arena_roar"
                }
            },
            
            "cesar": {
                "id": "cesar",
                "name": "Júlio César",
                "description": "O maior general e político de Roma. Conquistador das Gálias e ditador perpétuo.",
                "lore": "Veni, vidi, vici. César personifica o poder absoluto e a grandeza de Roma.",
                "rarity": "legendary",
                "production_bonus": 70.0,
                "visual_effects": {
                    "particle_color": (255, 215, 0),  # Dourado imperial
                    "animation": "imperial_aura"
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
            "gladio": "As forjas romanas agora produzem suas espadas!",
            "aqueduto": "A água pura agora flui para suas cidades!",
            "legiao": "Uma legião se alistou sob sua bandeira!",
            "senador": "Um senador influente juntou-se à sua causa!",
            "coliseu": "O povo aclama seu magnificente Coliseu!",
            "cesar": "Júlio César reconhece sua grandeza imperial!"
        }
        return unlock_texts.get(item_id, f"Você desbloqueou {item_id}!")
    
    def get_item_max_level_text(self, item_id):
        """Retorna texto quando um item atinge o nível máximo"""
        max_texts = {
            "gladio": "Seus gládios são lendários em todo o império!",
            "aqueduto": "Sua rede de aquedutos rivaliza com a da própria Roma!",
            "legiao": "Suas legiões são invencíveis como as de César!",
            "senador": "O Senado inteiro está sob sua influência!",
            "coliseu": "Seus anfiteatros superam o próprio Coliseu!",
            "cesar": "Você se tornou um imperador maior que César!"
        }
        return max_texts.get(item_id, f"{item_id} atingiu o máximo!")
        
    def get_visual_config(self, item_id):
        """Retorna configurações visuais para um item"""
        if item_id in self.items:
            return self.items[item_id].get("visual_effects", {})
        return {}