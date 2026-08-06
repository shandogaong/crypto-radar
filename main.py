from providers.database import initialize, save_pools, show_summary
from providers.geckoterminal import get_trending_pools

initialize()

pools=get_trending_pools()
save_pools(pools)
show_summary()
