from src.data_generator import generate_state

def test_state():
    assert len(generate_state())>0
