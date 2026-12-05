using Godot;

/// <summary>
/// Siren League golf stub: proves the vendored OpenFairway physics library
/// (addons/openfairway, MIT) runs inside this project. A driver shot is
/// integrated at OpenFairway's own 120 Hz using BallPhysics.CalculateForces
/// (gravity + drag + Magnus lift from the vendored code) until first ground
/// contact, then the carry distance is printed. Bounce/rollout response lives
/// in OpenFairway's own GolfBall (modules/openfairway/game) - this stub is
/// flight-only by design.
/// </summary>
public partial class GolfStub : Node3D
{
	private readonly BallPhysics _phys = new();
	private PhysicsParams _params;
	private MeshInstance3D _ball;
	private Vector3 _pos;
	private Vector3 _vel;
	private Vector3 _omega;
	private float _acc;
	private bool _flying;

	public override void _Ready()
	{
		_ball = GetNode<MeshInstance3D>("Ball");
		_params = new PhysicsParams
		{
			AirDensity = 1.225f,
			AirViscosity = 0.0000181f,
			DragScale = 1.0f,
			LiftScale = 1.0f,
			KineticFriction = 0.3f,
			RollingFriction = 0.12f,
			FloorNormal = Vector3.Up,
			InitialLaunchAngleDeg = 12.0f,
		};
		float speed = 70.0f; // m/s, tour-level driver ball speed
		float ang = Mathf.DegToRad(12.0f);
		_vel = new Vector3(0, Mathf.Sin(ang), -Mathf.Cos(ang)) * speed;
		_omega = new Vector3(-3000.0f * Mathf.Tau / 60.0f, 0, 0); // 3000 rpm backspin
		_pos = new Vector3(0, 1.0f, 0);
		_ball.GlobalPosition = _pos;
		_flying = true;
		GD.Print("GolfStub: driver launched (70 m/s, 12 deg, 3000 rpm) - integrating with OpenFairway BallPhysics");
	}

	public override void _PhysicsProcess(double delta)
	{
		if (!_flying)
			return;
		_acc += (float)delta;
		float dt = BallPhysics.SIMULATION_DT;
		int guard = 0;
		while (_acc >= dt && guard++ < 40)
		{
			_acc -= dt;
			Vector3 force = _phys.CalculateForces(_vel, _omega, false, _params);
			_vel += force / BallPhysics.MASS * dt;
			_pos += _vel * dt;
			_omega *= Mathf.Exp(-dt / BallPhysics.SPIN_DECAY_TAU); // stub-side spin decay
			if (_pos.Y <= BallPhysics.RADIUS && _vel.Y < 0)
			{
				_flying = false;
				GD.Print($"GolfStub: CARRY = {-_pos.Z:0.0} m (OpenFairway flight model)");
				break;
			}
		}
		_ball.GlobalPosition = _pos;
	}
}
