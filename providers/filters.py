def filter_pairs(pairs):

    filtered = []

    for pair in pairs:

        # Only BSC
        if pair.get("chainId") != "bsc":
            continue

        liquidity = pair.get("liquidity", {}).get("usd", 0)

        market_cap = pair.get("fdv", 0)

        volume = pair.get("volume", {}).get("h24", 0)

        # Filters
        if liquidity < 40000:
            continue

        if market_cap < 100000:
            continue

        if market_cap > 2000000:
            continue

        if volume < 100000:
            continue

        filtered.append(pair)

    return filtered