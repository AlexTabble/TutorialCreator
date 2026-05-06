import hashlib

from dataclasses import dataclass

@dataclass(frozen=True)
class SeedContext:

    base : int
    tutorial_id : str
    qid : str

    def derive(self) -> int:
        key = f"{self.tutorial_id}:{self.qid}:{self.base}"
        hash = hashlib.md5(key.encode('utf-8')).hexdigest()
        return int(hash,base=16) + 0xFFFF_FFFF
