"""Sensor transitions, target selection and callbacks during an authoritative step."""

from .world import World, catalog


def sensor(ctx, *, period=1, interactive_only=False, target_options=None, at=10):
    p = World(ctx, master=interactive_only)
    p.ship(1, radius=0, free=False)
    p.ship(2, pos=(at, 0, 0), radius=0, **(target_options or {}))
    p.call("AddProximitySensor", 1, 10, period, False, interactive_only)
    return p


def entries(p, name="DoProximity", owner=1):
    return [r[3] for r in p.events(name, owner)]


def test_a_free_ball_entering_exactly_at_the_proximity_radius_delivers_one_enter_notification_with_its_id(
    ctx,
):
    p = sensor(ctx, at=11)
    p.step()
    assert entries(p) == []
    p.place(2, 10)
    p.step()
    assert entries(p) == [[2, 1]]


def test_a_ball_remaining_inside_a_sensor_across_multiple_checks_does_not_repeat_the_enter_notification(
    ctx,
):
    p = sensor(ctx, at=4)
    p.step(7)
    assert entries(p) == [[2, 1]]


def test_a_ball_leaving_and_reentering_a_sensor_produces_leave_then_enter_for_that_ball(ctx):
    p = sensor(ctx, at=7)
    p.step()
    p.place(2, 11)
    p.step(2)
    p.place(2, 6)
    p.step()
    assert entries(p) == [[2, 1], [2, 0], [2, 1]]


def test_a_sensor_with_a_two_tick_period_issues_its_first_notification_at_the_second_tick(ctx):
    p = sensor(ctx, period=2)
    p.step()
    assert entries(p) == []
    p.step()
    assert entries(p) == [[2, 1]]


def test_two_sensors_with_different_periods_on_different_balls_report_entries_at_their_own_check_times(
    ctx,
):
    p = sensor(ctx, period=2)
    p.ship(3, pos=(16, 0, 0), radius=0, free=False)
    p.call("AddProximitySensor", 3, 10, 3, False, False)
    p.step(3)
    found = [(r[0], r[1], r[3]) for r in p.events("DoProximity")]
    assert found == [(1, 1, [2, 1]), (2, 3, [2, 1])]


def test_a_sensor_limited_to_interactive_balls_ignores_a_free_noninteractive_ball_until_it_becomes_interactive(
    ctx,
):
    p = sensor(ctx, interactive_only=True, target_options={"interactive": False})
    p.step()
    assert entries(p) == []
    p.call("SetBallInteractive", 2, True)
    p.step()
    assert entries(p) == [[2, 1]]


def test_a_proximity_sensor_ignores_a_ball_that_is_not_free_even_when_its_center_is_in_range(ctx):
    p = sensor(ctx, at=1, target_options={"free": False})
    p.step(2)
    assert entries(p) == []
    p.call("SetBallFree", 2, True)
    p.step()
    assert entries(p) == [[2, 1]]


def test_removing_a_sensor_before_its_next_check_prevents_further_notifications_to_its_former_owner(
    ctx,
):
    p = sensor(ctx, period=2)
    p.step()
    p.call("RemoveProximitySensor", 1)
    p.step(3)
    assert entries(p) == []


def test_a_stopped_ship_with_a_goto_notification_range_does_not_report_an_ordinary_approach_until_it_begins_moving(
    ctx,
):
    p = World(ctx)
    p.ship(1, speed=0, radius=0)
    p.call("SetNotificationRange", 1, 10)
    p.step()
    assert entries(p, "DoRange") == []
    p.call("GotoPoint", 1, 5, 0, 0)
    p.step()
    assert entries(p, "DoRange") == [[1]]


def test_a_goto_range_notification_uses_the_strict_boundary_while_a_proximity_sensor_includes_that_boundary(
    ctx,
):
    p = sensor(ctx)
    p.call("GotoPoint", 1, 10, 0, 0)
    p.call("SetNotificationRange", 1, 10)
    p.step()
    events = p.request("events")
    assert [r[3] for r in events if r[2] == "DoProximity"] == [[2, 1]]
    assert [r for r in events if r[2] == "DoRange"] == []
    p.call("GotoPoint", 1, 9.99, 0, 0)
    p.step()
    assert entries(p, "DoRange") == [[1]]


def test_tracking_a_designated_target_ignores_a_bystander_entering_the_same_radius(ctx):
    p = World(ctx)
    p.ship()
    p.ship(2, pos=(20, 0, 0))
    p.ship(3, pos=(30, 0, 0))
    p.call("SetTargetTracking", 1, 2, 10)
    p.place(3, 1)
    p.step()
    assert entries(p, "DoTargetTracking") == []
    p.place(2, 3)
    p.step()
    assert entries(p, "DoTargetTracking") == [[1]]


def test_a_tracked_target_exactly_at_its_range_threshold_reports_entry_only_after_moving_inside(
    ctx,
):
    p = World(ctx)
    p.ship(radius=0)
    p.ship(2, pos=(10, 0, 0), radius=0)
    p.call("SetTargetTracking", 1, 2, 10)
    p.step()
    assert entries(p, "DoTargetTracking") == []
    p.place(2, 9.99)
    p.step()
    assert entries(p, "DoTargetTracking") == [[1]]


def test_removing_a_sensor_owner_during_a_notification_does_not_interrupt_other_ships_next_tick(
    ctx,
):
    p = sensor(ctx)
    p.request(
        "watch",
        ball=1,
        event="DoProximity",
        action={"op": "call", "method": "RemoveBall", "args": [1, 0]},
    )
    p.step()
    assert entries(p) == [[2, 1]]
    p.goto(2)
    p.step(2)
    assert 1 not in p.request("ids") and p.motion(2)[3] > 70


def test_a_gameplay_callback_attempting_to_add_a_ball_during_warp_exit_creates_no_partial_ball_and_a_spawn_after_the_tick_succeeds(
    ctx,
):
    p = World(ctx)
    p.ship(1, vel=(100, 0, 0))
    p.call("WarpTo", 1, 1e8, 0, 0, 0, 3000)
    p.request("watch", ball=1, event="DoModeChange", action={"op": "spawn", "id": 91})
    p.step(50)
    events = p.request("events")
    assert any(r[1:] == [1, "DoModeChange", [3, 2]] for r in events)
    assert any(r[1:] == [1, "callback_error", ["RuntimeError"]] for r in events)
    assert 91 not in p.request("ids")
    assert p.ship(91) == 91 and 91 in p.request("ids")


def test_a_gameplay_callback_that_fails_for_one_ship_leaves_the_match_responsive_to_the_next_valid_command(
    ctx,
):
    p = sensor(ctx)
    p.request("watch", ball=1, event="DoProximity", action={"op": "raise"})
    p.step()
    assert [r[3] for r in p.events("callback_error")] == [["ValueError"]]
    p.goto(2, (0, 1, 0))
    p.step()
    assert p.motion(2)[4] > 0


CASES = catalog(globals())
