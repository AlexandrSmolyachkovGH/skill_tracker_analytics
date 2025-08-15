from app_project_task_report.utils.msg_creator import msg_creator


def test_msg_creator() -> None:
    root_title = msg_creator.get_root_title()
    root_description = msg_creator.get_root_description()

    assert root_title == "Skill Tracker Analytics Service"
    assert root_description.startswith("REST API")
