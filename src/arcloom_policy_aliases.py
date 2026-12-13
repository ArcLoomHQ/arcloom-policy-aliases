import re
from typing import Optional

from arcloom.plugins import Plugin, PluginContext
from arcloom_policy_basic import SERVICE, basic_search


ALIASES = {"parcel": "shipping", "refund": "return"}


def alias_search(query: str) -> Optional[str]:
    words = re.findall(r"[a-z]+", query.casefold())
    return basic_search(" ".join(ALIASES.get(word, word) for word in words))


def setup_aliases(ctx: PluginContext) -> None:
    ctx.provide(SERVICE, alias_search)


alias_provider = Plugin(
    name="policy-aliases", version="1.0.0", provides=(SERVICE,), setup=setup_aliases,
)
