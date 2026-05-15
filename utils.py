from cachetools import TTLCache

# Caché en memoria con TTL de 5 minutos y máximo 100 entradas
cache = TTLCache(maxsize=100, ttl=300)