import hashlib

from dataclasses import dataclass

@dataclass(frozen=True)
class SeedContext:
    """
    Dataclass that hashes three types into a unique integer to be used for generating
    a deterministic seed generator object

    attributes:
        base: integer value of a question number
        tutorial_id: string value of tutorial id
        qid: string value of a question id
    """

    base : int
    tutorial_id : str
    qid : str

    def derive(self) -> int:
        """
        hashes the three attributes of seedcontext into a string using `hashlib.md5`
        """
        key = f"{self.tutorial_id}:{self.qid}:{self.base}"
        hash = hashlib.md5(key.encode('utf-8')).hexdigest()
        return int(hash,base=16) + 0xFFFF_FFFF
