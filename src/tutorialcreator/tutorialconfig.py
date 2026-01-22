import yaml

class TutorialConfig:

    def __init__(self, config_path: str, header_template_path: str):

        self.path = config_path
        self.__conf: dict = self.__load()
        self.header_template = header_template_path

    def __load(self) -> dict:
        with open(self.path, "r") as fp:
            return yaml.safe_load(fp)

    def get_question_params(self, id: str) -> dict:
        params = self.__conf["questions"].get(id)["params"]
        if params is None:
            return {'default':0}
        return params

    def get_tutorial_yaml(self) -> dict:
        return self.__conf.get("tutorial")["yaml"]

    def get_tutorial_metadata(self) -> dict:
        return self.__conf.get("tutorial")["metadata"]

    def get_tutorial_header(self) -> dict:
        return self.__conf.get("tutorial")["header"]
