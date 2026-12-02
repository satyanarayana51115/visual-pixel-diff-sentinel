import os
import pytest
from PIL import Image
from app.visual_engine import compute_pixel_diff, run_visual_audit

BASE_URL = "http://127.0.0.1:8000"


@pytest.mark.asyncio
async def test_1_baseline_self_consistency():
    """Verify /ui-v1 vs /ui-v1 produces 0.0% pixel drift (PASS)."""
    report = await run_visual_audit(
        baseline_url=f"{BASE_URL}/ui-v1",
        candidate_url=f"{BASE_URL}/ui-v1",
        threshold_percent=0.1,
    )
    assert report["status"] == "PASS"
    assert report["mismatch_percent"] == 0.0
    assert report["mismatched_pixels"] == 0


@pytest.mark.asyncio
async def test_2_detect_ui_v2_visual_regression():
    """Verify /ui-v1 vs /ui-v2 catches CSS shift, color drift, and clipped button (FAIL)."""
    report = await run_visual_audit(
        baseline_url=f"{BASE_URL}/ui-v1",
        candidate_url=f"{BASE_URL}/ui-v2",
        threshold_percent=0.1,
    )
    assert report["status"] == "FAIL"
    assert report["mismatch_percent"] > 10.0
    assert report["mismatched_pixels"] > 20000


@pytest.mark.asyncio
async def test_3_heatmap_and_snapshot_artifacts_created():
    """Verify baseline, candidate, and diff heatmap PNG files exist with exact 420x330 dimensions."""
    report = await run_visual_audit(
        baseline_url=f"{BASE_URL}/ui-v1",
        candidate_url=f"{BASE_URL}/ui-v2",
        threshold_percent=0.1,
    )
    for key in ("baseline_path", "candidate_path", "diff_path"):
        assert os.path.exists(report[key])
        with Image.open(report[key]) as img:
            assert img.size == (420, 330)


@pytest.mark.asyncio
async def test_4_relaxed_threshold_tolerance_override():
    """Verify audit passes when drift percentage stays within a relaxed threshold."""
    report = await run_visual_audit(
        baseline_url=f"{BASE_URL}/ui-v1",
        candidate_url=f"{BASE_URL}/ui-v2",
        threshold_percent=60.0,
    )
    assert report["status"] == "PASS"
    assert report["mismatch_percent"] <= 60.0


def test_5_auto_resize_dimension_mismatch_handling(tmp_path):
    """Verify compute_pixel_diff safely handles candidate images with different dimensions."""
    base_path = str(tmp_path / "base.png")
    cand_path = str(tmp_path / "cand.png")
    diff_path = str(tmp_path / "diff.png")

    Image.new("RGB", (420, 330), color=(30, 41, 59)).save(base_path)
    Image.new("RGB", (210, 165), color=(30, 41, 59)).save(cand_path)

    result = compute_pixel_diff(base_path, cand_path, diff_path)
    assert result["status"] == "PASS"
    assert result["mismatch_percent"] == 0.0
    assert os.path.exists(diff_path)