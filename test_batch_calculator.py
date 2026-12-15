from batch_calculator import process_calculation

def test_process_calculation_addition():
	assert process_calculation("add", "9", "3") == ("OK", 12, "")
