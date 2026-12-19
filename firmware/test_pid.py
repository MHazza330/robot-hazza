from pid import PID


def test_proporsional():
    pid = PID(kp=2.0)
    assert pid.update(setpoint=10, measurement=8, dt=0.1) == 4.0


def test_saturasi():
    pid = PID(kp=100.0, out_min=-50, out_max=50)
    assert pid.update(10, 0, 0.1) == 50


def test_anti_windup():
    pid = PID(kp=0.0, ki=1.0, i_limit=5.0)
    for _ in range(10):
        pid.update(100, 0, 1.0)
    assert pid.integral == 5.0
