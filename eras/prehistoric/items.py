"""
Definições dos itens da era pré-histórica
"""

class PrehistoricItems:
    def __init__(self):
        self.items = {
            "pedra_lascada": {
                "id": "pedra_lascada",
                "name": "Pedra Lascada",
                "description": "Ferramenta primitiva básica feita de sílex. Permite cortar, raspar e caçar.",
                "lore": "A primeira tecnologia da humanidade. Com ela, nossos ancestrais dominaram o mundo.",
                "rarity": "common",
                "production_bonus": 0.3,
                "visual_effects": {
                    "particle_color": (128, 128, 128),  # Cinza como pedra
                    "animation": "strike"
                }
            },
            
            "vara_pesca": {
                "id": "vara_pesca",
                "name": "Vara de Pesca",
                "description": "Vara simples para pescar nos rios. Garante fonte constante de alimento.",
                "lore": "O rio oferece seus tesouros para quem souber esperar pacientemente.",
                "rarity": "common",
                "production_bonus": 0.8,
                "visual_effects": {
                    "particle_color": (0, 100, 255),  # Azul como água
                    "animation": "fishing"
                }
            },
            
            "machado": {
                "id": "machado",
                "name": "Machado de Pedra",
                "description": "Ferramenta robusta para derrubar árvores e construir abrigos.",
                "lore": "Com o machado, a floresta se torna nossa aliada, não mais um obstáculo.",
                "rarity": "uncommon",
                "production_bonus": 2.0,
                "visual_effects": {
                    "particle_color": (139, 69, 19),  # Marrom como madeira
                    "animation": "chop"
                }
            },
            
            "trabalhador": {
                "id": "trabalhador",
                "name": "Trabalhador Tribal",
                "description": "Caçador experiente da tribo. Conhece os segredos da sobrevivência.",
                "lore": "Unidos somos fortes. Cada membro da tribo é valioso para nossa sobrevivência.",
                "rarity": "rare",
                "production_bonus": 5.0,
                "visual_effects": {
                    "particle_color": (210, 180, 140),  # Cor de pele
                    "animation": "work"
                }
            },
            
            "caverna": {
                "id": "caverna",
                "name": "Caverna Segura",
                "description": "Abrigo natural que protege da chuva e dos predadores noturnos.",
                "lore": "A caverna é nosso primeiro lar. Nela, descobrimos a arte e o fogo sagrado.",
                "rarity": "epic",
                "production_bonus": 15.0,
                "visual_effects": {
                    "particle_color": (64, 64, 64),  # Cinza escuro
                    "animation": "shelter"
                }
            },
            
            "diplodoco": {
                "id": "diplodoco",
                "name": "Dinossauro Diplodoco",
                "description": "Gigante herbívoro domesticado. Seu tamanho impressiona e atrai recursos.",
                "lore": "Mesmo os maiores gigantes podem ser nossos amigos. O diplodoco é prova disso.",
                "rarity": "epic",
                "production_bonus": 40.0,
                "visual_effects": {
                    "particle_color": (34, 139, 34),  # Verde como vegetação
                    "animation": "stomp"
                }
            },
            
            "t_rex": {
                "id": "t_rex",
                "name": "T-Rex Domesticado",
                "description": "O rei dos predadores agora luta ao seu lado. Nada pode detê-lo!",
                "lore": "O T-Rex domesticado representa o máximo poder da era pré-histórica.",
                "rarity": "legendary",
                "production_bonus": 80.0,
                "visual_effects": {
                    "particle_color": (255, 0, 0),  # Vermelho como sangue
                    "animation": "roar"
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
            "pedra_lascada": "Você dominou a arte de lascar pedras!",
            "vara_pesca": "O rio agora fornece peixes para sua tribo!",
            "machado": "As árvores tremem diante do seu machado!",
            "trabalhador": "Um guerreiro experiente se juntou à sua tribo!",
            "caverna": "Você encontrou o abrigo perfeito!",
            "diplodoco": "Um gigante herbívoro aceita sua liderança!",
            "t_rex": "O rei dos dinossauros reconhece seu poder!"
        }
        return unlock_texts.get(item_id, f"Você desbloqueou {item_id}!")
    
    def get_item_max_level_text(self, item_id):
        """Retorna texto quando um item atinge o nível máximo"""
        max_texts = {
            "pedra_lascada": "Você possui as melhores ferramentas de pedra!",
            "vara_pesca": "Todos os peixes do rio são seus!",
            "machado": "Nenhuma árvore resiste ao seu machado!",
            "trabalhador": "Sua tribo é a mais forte da região!",
            "caverna": "Suas cavernas são lendárias!",
            "diplodoco": "Você lidera uma manada completa de diplodocos!",
            "t_rex": "O T-Rex é seu companheiro mais leal!"
        }
        return max_texts.get(item_id, f"{item_id} atingiu o máximo!")
        
    def get_visual_config(self, item_id):
        """Retorna configurações visuais para um item"""
        if item_id in self.items:
            return self.items[item_id].get("visual_effects", {})
        return {}