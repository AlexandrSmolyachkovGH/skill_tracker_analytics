class MsgCreator:
    def get_root_title(self) -> str:
        message = "Skill Tracker Analytics Service"
        return message

    def get_root_description(self) -> str:
        message = (
            "REST API for handling statistic data related to "
            "the Skill Tracker application"
        )
        return message


msg_creator = MsgCreator()
