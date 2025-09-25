import pygame
import os

# Inicializa o Pygame (necessário para carregar fontes)
pygame.init()
pygame.font.init()

# --- Configurações da Tela ---
SCREEN_WIDTH = 360
SCREEN_HEIGHT = 640

# --- Cores ---
WHITE = (255, 255, 255)
WHITE50 = (255, 255, 255, 128)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)
GREEN = (34, 139, 34)
GOLD = (255, 215, 0)
RED = (220, 20, 60)
BLUE = (30, 144, 255)
GRAY = (128, 128, 128)
LIGHT_GRAY = (211, 211, 211)
DARK_GREEN = (0, 100, 0)

# --- Fontes ---
def load_font(name, size, fallback_file="seguisym.ttf"):
    try:
        font = pygame.font.SysFont(name, size)
        if font is None:
            raise Exception("Fonte não encontrada no sistema.")
        return font
    except:
        return pygame.font.Font(os.path.join(os.getcwd(), fallback_file), size)

FONT_LARGE  = load_font("Segoe UI Symbol", 48)
FONT_MEDIUM = load_font("Segoe UI Symbol", 36)
FONT_SMALL  = load_font("Segoe UI Symbol", 24)
FONT_TINY   = load_font("Segoe UI Symbol", 18)

# --- Imagens e Assets ---
assets_path = os.path.join(os.path.dirname(__file__), 'assets')
BACKGROUND_IMAGE_PATH = "./assets/images/PreHistoria/background.png"

# Caminhos das imagens de recursos
BONE_IMAGE_PATH = "./assets/images/PreHistoria/osso.png"
PERNIL_IMAGE_PATH = "./assets/images/PreHistoria/pernil.png"

# --- Caminhos das imagens dos itens da loja ---
# IMPORTANTE: Verifique se estes caminhos estão corretos no seu sistema
ERA_CONFIGS = {
    1: {
        "name": "Pré-História",
        "background": "./assets/images/PreHistoria/background.png",
        "items": {
            "pedra_lascada": {
                "image": "./assets/images/PreHistoria/pedra.png",
                "size": (60, 60)
            },
            "vara_pesca": {
                "image": "./assets/images/PreHistoria/vara_pesca.png",
                "size": (60, 60)
            },
            "machado": {
                "image": "./assets/images/PreHistoria/machado.png",
                "size": (60, 60)
            },
            "trabalhador": {
                "image": "./assets/images/PreHistoria/cave_man.png",
                "size": (60, 60)
            },
            "caverna": {
                "image": "./assets/images/PreHistoria/caverna.png",
                "size": (60, 60)  # Cavernas 60s
            },
            "diplodoco": {
                "image": "./assets/images/PreHistoria/diplodoco.png",
                "size": (60, 60)  # Dinossauros 60s
            },
            "t_rex": {
                "image": "./assets/images/PreHistoria/t_rex.png",
                "size": (60, 60)  # T-Rex ainda 60r
            }
        }
    },

    2: {
        "name": "Egito Antigo",
        "background": "./assets/images/IdadeMedia/background.png",
        "items": {
            "espada": {
                "image": "./assets/images/IdadeMedia/espada.png",
                "size": (60, 60)
            },
            "arco_flecha": {
                "image": "./assets/images/IdadeMedia/arco_flecha.png",
                "size": (60, 60)
            },
            "catapulta": {
                "image": "./assets/images/IdadeMedia/catapulta.png",
                "size": (60, 60)
            },
            "soldado": {
                "image": "./assets/images/IdadeMedia/soldado.png",
                "size": (60, 60)
            },
            "castelo": {
                "image": "./assets/images/IdadeMedia/castelo.png",
                "size": (60, 60)
            },
            "dragao": {
                "image": "./assets/images/IdadeMedia/dragao.png",
                "size": (60, 60)
            }
        }
    }
}

# --- Botões (Retângulos estáticos) ---
BUTTONS = {
    "click_area": pygame.Rect(50, 100, 260, 490),
    "shop_button": pygame.Rect(SCREEN_WIDTH - 120, 30, 100, 40),
    "back_button": pygame.Rect(20, 20, 100, 40),
    "continue_intro": pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 100, 200, 50),
    "continue_ending": pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 100, 200, 50)
}

# --- Metas do Jogo ---
ERA_TARGET_BONES = 50000

# --- Configurações de Efeitos Visuais ---
FLOATING_ICON_SETTINGS = {
    "bone": {
        "size": (32, 32),  # Tamanho do ícone do osso
        "speed": -80,      # Velocidade de subida (pixels por segundo)
        "duration": 1.5,   # Duração em segundos
        "fade_start": 0.8  # Quando começa a esmaecer (porcentagem da duração)
    },
    "pernil": {
        "size": (40, 40),  # Tamanho do ícone do pernil (um pouco maior)
        "speed": -100,     # Velocidade de subida
        "duration": 2.0,   # Duração maior para pernil
        "fade_start": 0.6  # Começa a esmaecer mais cedo
    }
}

# --- FUNÇÃO DE DEBUG PARA VERIFICAR ARQUIVOS ---
def check_image_files():
    """Verifica se todos os arquivos de imagem existem."""
    print("\n=== VERIFICANDO ARQUIVOS DE IMAGEM ===")
    
    # Verifica background
    if os.path.exists(BACKGROUND_IMAGE_PATH):
        print(f"✅ Background encontrado: {BACKGROUND_IMAGE_PATH}")
    else:
        print(f"❌ Background não encontrado: {BACKGROUND_IMAGE_PATH}")
    
    # Verifica imagens de recursos
    if os.path.exists(BONE_IMAGE_PATH):
        print(f"✅ Imagem do osso encontrada: {BONE_IMAGE_PATH}")
    else:
        print(f"❌ Imagem do osso não encontrada: {BONE_IMAGE_PATH}")
    
    if os.path.exists(PERNIL_IMAGE_PATH):
        print(f"✅ Imagem do pernil encontrada: {PERNIL_IMAGE_PATH}")
    else:
        print(f"❌ Imagem do pernil não encontrada: {PERNIL_IMAGE_PATH}")
    
    # Verifica imagens da loja
    print("\n--- Imagens da Loja ---")
    for era_key, era_data in ERA_CONFIGS.items():
        for item_key, item_data in era_data["items"].items():
            image_path = item_data["image"]
            if os.path.exists(image_path):
                print(f"✅ {era_key} - {item_key}: {image_path}")
            else:
                print(f"❌ {era_key} - {item_key}: {image_path} - ARQUIVO NÃO ENCONTRADO")

    print("=" * 40)

# Execute esta função no início do seu programa para debug
if __name__ == "__main__":
    check_image_files()