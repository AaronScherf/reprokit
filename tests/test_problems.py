from reprokit.problems import Problem


def test_problem_str_names_file_field_and_message():
    assert str(Problem("a.yaml", "deliverables[0].audience", "required")) == "a.yaml: deliverables[0].audience: required"


def test_problem_str_omits_an_empty_location():
    assert str(Problem("a.yaml", "", "directory not found")) == "a.yaml: directory not found"
