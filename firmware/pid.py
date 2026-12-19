class PID:
    def __init__(self, kp, ki=0.0, kd=0.0, out_min=-100.0, out_max=100.0, i_limit=50.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.i_limit = i_limit
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        self.integral += error * dt
        # anti-windup: batasi akumulasi integral
        self.integral = max(-self.i_limit, min(self.i_limit, self.integral))
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        output = self.kp * error + self.ki * self.integral + self.kd * derivative
        return max(self.out_min, min(self.out_max, output))
