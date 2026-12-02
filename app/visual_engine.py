import os
import numpy as np
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright


async def capture_screenshot(url: str, output_path: str, viewport_width: int = 420, viewport_height: int = 330) -> str:
    """Captures a deterministic fixed-viewport screenshot matching the exact 420x330 card."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={"width": viewport_width, "height": viewport_height},
            device_scale_factor=1,
        )
        page = await context.new_page()
        await page.goto(url, wait_until="networkidle")
        await page.screenshot(path=output_path, animations="disabled")
        await browser.close()
    return output_path


def compute_pixel_diff(
    baseline_path: str,
    candidate_path: str,
    diff_output_path: str,
    channel_tolerance: int = 10,
) -> dict:
    """
    Zero-LLM Deterministic Pixel-by-Pixel Comparison using NumPy & Pillow.
    Highlights drifted regions in bright crimson (#FF143C) on a dimmed composite.
    """
    os.makedirs(os.path.dirname(diff_output_path), exist_ok=True)

    base_img = Image.open(baseline_path).convert("RGB")
    cand_img = Image.open(candidate_path).convert("RGB")

    if base_img.size != cand_img.size:
        cand_img = cand_img.resize(base_img.size)

    base_arr = np.asarray(base_img, dtype=np.int16)
    cand_arr = np.asarray(cand_img, dtype=np.int16)

    abs_diff = np.abs(base_arr - cand_arr)
    max_channel_diff = np.max(abs_diff, axis=2)

    mismatch_mask = max_channel_diff > channel_tolerance
    total_pixels = mismatch_mask.size
    mismatched_pixels = int(np.sum(mismatch_mask))
    mismatch_percent = round((mismatched_pixels / total_pixels) * 100, 3)

    dimmed = (cand_arr * 0.35).astype(np.uint8)
    dimmed[mismatch_mask] = [255, 20, 60]

    diff_img = Image.fromarray(dimmed, mode="RGB")

    if mismatched_pixels == 0:
        # PASS case: keep 100% original brightness with a crisp green border
        diff_img = cand_img.copy()
        draw = ImageDraw.Draw(diff_img)
        draw.rectangle(
            [0, 0, base_img.width - 1, base_img.height - 1],
            outline=(0, 255, 136),
            width=5,
        )
    else:
        # FAIL case: dim background to 35% so Crimson Red diff pixels pop clearly
        dimmed = (cand_arr * 0.35).astype(np.uint8)
        dimmed[mismatch_mask] = [255, 20, 60]
        diff_img = Image.fromarray(dimmed, mode="RGB")

        ys, xs = np.where(mismatch_mask)
        min_x, max_x = int(xs.min()), int(xs.max())
        min_y, max_y = int(ys.min()), int(ys.max())
        draw = ImageDraw.Draw(diff_img)
        draw.rectangle(
            [max(0, min_x - 4), max(0, min_y - 4), min(base_img.width - 1, max_x + 4), min(base_img.height - 1, max_y + 4)],
            outline=(251, 191, 36),
            width=4,
        )

    diff_img.save(diff_output_path)

    return {
        "total_pixels": total_pixels,
        "mismatched_pixels": mismatched_pixels,
        "mismatch_percent": mismatch_percent,
        "status": "PASS" if mismatch_percent <= 0.1 else "FAIL",
        "baseline_path": baseline_path,
        "candidate_path": candidate_path,
        "diff_path": diff_output_path,
    }


async def run_visual_audit(baseline_url: str, candidate_url: str, threshold_percent: float = 0.1) -> dict:
    """End-to-end visual audit pipeline: capture baseline, capture candidate, compute diff."""
    baseline_img = "baselines/ui_v1_baseline.png"
    candidate_img = "diffs/ui_candidate.png"
    diff_img = "diffs/ui_diff_report.png"

    await capture_screenshot(baseline_url, baseline_img)
    await capture_screenshot(candidate_url, candidate_img)

    result = compute_pixel_diff(baseline_img, candidate_img, diff_img)
    result["threshold_percent"] = threshold_percent
    result["status"] = "PASS" if result["mismatch_percent"] <= threshold_percent else "FAIL"
    return result