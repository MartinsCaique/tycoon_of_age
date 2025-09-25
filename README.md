# Instruções do Copilot para Capitalism Tycoon

## Visão Geral do Projeto

Este é um jogo de tycoon/clicker temático que simula a evolução da humanidade através de diferentes eras históricas. O jogador progride da era pré-histórica até a era alienígena, coletando recursos, comprando upgrades e enfrentando eventos específicos de cada época.

## Arquitetura Principal

### Estrutura Modular por Eras
O jogo é organizado em **6 eras distintas** em [`eras/`](eras/):
- `prehistoric/` - Era Pré-histórica (coleta de ossos)
- `egypt/` - Antigo Egito  
- `rome/` - Império Romano
- `modern/` - Era Moderna
- `contemporary/` - Era Contemporânea
- `alien/` - Era Alienígena

Cada era possui sua própria configuração modular:
- `era_config.py` - Recursos, multiplicadores, objetivos
- `items.py` - Itens de loja específicos da era
- `events.py` - Eventos aleatórios temáticos
- `background.py` - Assets visuais e música

### Sistema de Núcleo
- **Game Engine:** [`core/game_engine.py`](core/game_engine.py) - Loop principal, coordenação de sistemas
- **Game State:** [`core/game_state.py`](core/game_state.py) - Estado global do jogo, recursos, progresso
- **Event System:** [`core/event_system.py`](core/event_system.py) - Sistema de eventos pub/sub
- **Save System:** [`core/save_system.py`](core/save_system.py) - Persistência de dados

### Sistemas Especializados ([`systems/`](systems/))
- **Production System:** [`production_system.py`](systems/production_system.py) - Geração automática de recursos
- **Shop System:** [`shop_system.py`](systems/shop_system.py) - Lógica de compras e upgrades
- **Achievement System:** [`achievement_system.py`](systems/achievement_system.py) - Sistema de conquistas
- **Effect System:** [`effect_system.py`](systems/effect_system.py) - Efeitos visuais e animações
- **Roulette System:** [`roulette_system.py`](systems/roulette_system.py) - Mini-jogo de roleta

### Interface Modular ([`ui/`](ui/))
- **Base Screen:** [`base_screen.py`](ui/base_screen.py) - Classe base para todas as telas
- **UI Manager:** [`ui_manager.py`](ui/ui_manager.py) - Gerenciamento de transições e estado da UI
- **Componentes:** [`components/`](ui/components/) - Botões, barras de progresso, displays reutilizáveis
- **Telas:** [`screens/`](ui/screens/) - Implementações específicas (intro, jogo, loja, roleta, final)

## Padrões Arquiteturais Únicos

### Sistema de Eras
Cada era é um módulo auto-contido que define:
```python
# Exemplo de era_config.py
ERA_CONFIG = {
    "name": "Pré-História",
    "primary_currency": "bones",
    "secondary_currency": "pernil", 
    "win_condition": {"bones": 1000000},
    "background_music": "prehistoric.mp3"
}
```

### Sistema Pub/Sub para Eventos
O [`core/event_system.py`](core/event_system.py) permite comunicação desacoplada entre sistemas:
- Achievements escutam eventos de progresso
- UI reage a mudanças de recursos
- Efeitos visuais são acionados por ações do jogador

### Componentes UI Reutilizáveis
- [`Button`](ui/components/button.py) - Botões interativos com estados visuais
- [`FloatingText`](ui/components/floating_text.py) - Textos animados ("+100 bones")
- [`ProgressBar`](ui/components/progress_bar.py) - Barras de progresso para objetivos
- [`ResourceDisplay`](ui/components/resource_display.py) - Displays de recursos com formatação

### Utilitários Especializados ([`utils/`](utils/))
- [`image_loader.py`](utils/image_loader.py) - Cache e carregamento de assets por era
- [`math_utils.py`](utils/math_utils.py) - Funções matemáticas para cálculos de jogo
- [`helpers.py`](utils/helpers.py) - Funções auxiliares gerais

## Fluxos de Desenvolvimento

### Adicionando Nova Era
1. Criar pasta em [`eras/nova_era/`](eras/)
2. Implementar `era_config.py`, `items.py`, `events.py`, `background.py`
3. Adicionar assets em [`assets/images/nova_era/`](assets/images/)
4. Registrar progressão no [`core/game_state.py`](core/game_state.py)

### Adicionando Novo Sistema
1. Criar classe em [`systems/novo_sistema.py`](systems/)
2. Registrar no [`core/game_engine.py`](core/game_engine.py)
3. Usar [`event_system`](core/event_system.py) para comunicação

### Testando Funcionalidades
```bash
python -m pytest tests/
python -m pytest tests/test_systems.py::TestShopSystem
```

## Convenções Específicas

### Estrutura de Assets
```
assets/
├── images/
│   ├── prehistoric/  # Assets específicos da era
│   ├── egypt/
│   └── ui/          # Assets globais da interface
├── audio/
│   ├── music/       # Música de fundo por era
│   └── sfx/         # Efeitos sonoros
```

### Nomenclatura de Eventos
- `resource_gained` - Quando recursos são obtidos
- `item_purchased` - Quando item é comprado
- `era_completed` - Quando era é concluída
- `achievement_unlocked` - Quando conquista é desbloqueada

### Padrão de Configuração
Cada sistema usa dicionários de configuração centralizados, permitindo fácil balanceamento sem alterar código.

## Pontos de Integração

- **Save System** - Serialização JSON em `~/.capitalism_tycoon/`
- **Asset Loading** - Carregamento lazy com fallbacks gracioso
- **Audio System** - Pygame mixer com controle de volume por categoria
- **Event System** - Comunicação assíncrona entre todos os sistemas

Este projeto demonstra uma arquitetura escalável para jogos casuais, com separação clara de responsabilidades e extensibilidade através do sistema modular de eras.