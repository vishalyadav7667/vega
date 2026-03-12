from greedy import TrafficController
from database import init_db, log_decision, print_stats
from simulation import run_simulation

# ─────────────────────────────────────────────
#  CONFIGURATION — Change these settings here
# ─────────────────────────────────────────────

# Set DEMO_MODE = True if you don't have real traffic videos yet
# Set DEMO_MODE = False when you have videos in the videos/ folder
DEMO_MODE = False

# To test emergency vehicle feature during demo:
# Set to 'A' or 'B' to force emergency on that lane
# Set to None to disable
EMERGENCY_DEMO_LANE = None

# Paths to your traffic videos (only used when DEMO_MODE = False)
LANE_VIDEOS = {
    'A': 'videos/lane_a.mp4',
    'B': 'videos/lane_b.mp4'
}

# ─────────────────────────────────────────────

if __name__ == '__main__':
    print("=" * 50)
    print("  🚦 Smart Traffic Signal System Starting...")
    print("=" * 50)

    # Step 1: Initialize database
    init_db()

    # Step 2: Create greedy controller
    controller = TrafficController()

    if DEMO_MODE:
        print("\n⚡ Running in DEMO MODE (random vehicle counts)")
        print("   Press E in the window to toggle emergency vehicle demo")
        print("   Press Ctrl+C in terminal to stop and see DB stats\n")
    else:
        print("\n📹 Running with real videos from 'videos/' folder\n")

    try:
        # Step 3: Start simulation
        run_simulation(
            controller=controller,
            log_decision_func=log_decision,
            lane_videos=LANE_VIDEOS,
            use_demo_mode=DEMO_MODE,
            emergency_demo_lane=EMERGENCY_DEMO_LANE
        )
    except KeyboardInterrupt:
        # When you press Ctrl+C, show database stats
        print("\n\n⛔ Simulation stopped.")
        print_stats()
