# Run by the build, which fails when a provider or the fork's change is missing
from cps.metadata_helper import _select_metadata_result as select
from cps.search_metadata import cl
from cps.services.Metadata import MetaRecord

assert "livelib" in [provider.__id__ for provider in cl], "livelib was not loaded"
record = MetaRecord(id=1, title="Дилетант №133. Январь 2027", authors=[], url="", source=None)
name = "Diletant 012027 kinoknight"
assert select([record], None, name) is None, "a different title is accepted without a score"
record.confidence_score = 1.0
assert select([record], None, name) is record, "an exact match is rejected"
print("livelib is loaded, and exact matches are accepted")
