import pytest
from core.game_state import GameState
from systems.shop_system import ShopSystem
from eras.prehistoric.era_config import PrehistoricEra
from eras.egypt.era_config import EgyptEra

@pytest.fixture(autouse=True)
def mock_pygame(mocker):
    mocker.patch('pygame.init', return_value=None)
    mocker.patch('pygame.font.init', return_value=None)
    mocker.patch('utils.image_loader.ImageLoader.load_background', return_value=None)
    mocker.patch('utils.image_loader.ImageLoader.load_resource_image', return_value=None)
    mocker.patch('utils.image_loader.ImageLoader.load_shop_items', return_value={})

@pytest.fixture
def game_state():
    # Usa o GameState já refatorado que inicia com a primeira era da lista
    return GameState()

def test_era_advancement_from_prehistoric_to_egypt(game_state):
    # --- 1. Arrange ---
    assert isinstance(game_state.current_era, PrehistoricEra)
    shop_system = ShopSystem(game_state)
    prehistoric_items = game_state.current_era.get_shop_items()

    print("\nSimulando compra de todos os itens da Era Pré-Histórica...")
    for item_key, item_details in prehistoric_items.items():
        item_details["owned"] = item_details.get("max_owned", 1)
    
    # --- 2. Act ---
    can_advance = shop_system.check_era_advancement()
    print(f"Pode avançar para a próxima era? {can_advance}")
    assert can_advance, "A condição para avançar de era não foi atingida."

    print("Iniciando transição para a Era do Egito...")
    transition_successful = game_state.advance_to_next_era()
    assert transition_successful, "A transição de era falhou."

    # --- 3. Assert ---
    print("Verificando estado do jogo após a transição...")
    assert isinstance(game_state.current_era, EgyptEra), "A era atual não foi alterada para EgyptEra."
    
    # Verifica os nomes das moedas da nova era
    primary_currency = game_state.current_era.currency_names["primary"].lower()
    secondary_currency = game_state.current_era.currency_names["secondary"].lower()
    assert primary_currency == "trigo"
    assert secondary_currency == "ouro"
    
    # Verifica se os recursos foram resetados e os novos existem
    assert game_state.get_resource(primary_currency) == 0
    assert game_state.get_resource(secondary_currency) == 0
    
    # Verifica se o ShopSystem consegue lidar com os itens da nova era
    egypt_shop_items = game_state.current_era.get_shop_items()
    item_sal = egypt_shop_items["sal"]
    
    # Dá ao jogador recursos suficientes usando os nomes dinâmicos
    game_state.add_resource(primary_currency, item_sal["current_price_atual"])
    game_state.add_resource(secondary_currency, item_sal["current_price_bonus"])
    
    assert shop_system.can_afford_item("sal", item_sal), "ShopSystem falhou ao verificar a compra com as moedas genéricas."
    
    print("Transição de era e verificação de moedas genéricas bem-sucedida!")