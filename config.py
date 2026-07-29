# config.py - настройки игры

# Название игры
GAME_TITLE = "🎮 ИГРА ДЛЯ ЛЕШИ 🎮"

# Пути к папкам
IMAGES_PATH = "images"
SOUNDS_PATH = "sounds"

# Пути к фото героев
HERO_IMAGES = {
    "Собака": f"{IMAGES_PATH}/heroes/dog.jpg",
    "Гусь": f"{IMAGES_PATH}/heroes/goose.jpg"
}

# Пути к фото локаций
LOCATION_IMAGES = {
    "Собака": {
        "Квартира": f"{IMAGES_PATH}/locations/dog_flat.jpg",
        "Дача": f"{IMAGES_PATH}/locations/dog_dacha.jpg"
    },
    "Гусь": {
        "Квартира": f"{IMAGES_PATH}/locations/goose_flat.jpg",
        "Дача": f"{IMAGES_PATH}/locations/goose_dacha.jpg"
    }
}

# Пути к фото действий
ACTION_IMAGES = {
    "Собака": {
        "играет": f"{IMAGES_PATH}/actions/dog_play.jpg",
        "кушает": f"{IMAGES_PATH}/actions/dog_feed.jpg",
        "оделся": f"{IMAGES_PATH}/actions/dog_dress.jpg"
    },
    "Гусь": {
        "играет": f"{IMAGES_PATH}/actions/goose_play.jpg",
        "кушает": f"{IMAGES_PATH}/actions/goose_feed.jpg",
        "оделся": f"{IMAGES_PATH}/actions/goose_dress.jpg"
    }
}

# Звуки
SOUNDS = {
    "Собака": f"{SOUNDS_PATH}/bark.wav",
    "Гусь": f"{SOUNDS_PATH}/goose.wav"
}

# Тексты для действий
ACTION_TEXTS = {
    "играет": "играет 🎮",
    "кушает": "кушает 🍕",
    "оделся": "оделся 👕"
}

ACTION_EMOJIS = {
    "играет": "🎮",
    "кушает": "🍕",
    "оделся": "👕"
}