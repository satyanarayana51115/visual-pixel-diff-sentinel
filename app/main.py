from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Visual Pixel-Diff Sentinel Target Portal")


@app.get("/ui-v1", response_class=HTMLResponse)
async def baseline_ui():
    """Golden Baseline UI (Version 1.0) - Full-Box Card with Gold Border"""
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Enterprise Checkout - v1.0 (Baseline)</title>
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; font-family: Arial, sans-serif; }
            html, body { background-color: #1e293b; color: #ffffff; width: 420px; height: 330px; overflow: hidden; }
            .card {
                background: #1e293b;
                border: 5px solid #fbbf24;
                padding: 18px 20px;
                width: 420px;
                height: 330px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
            }
            .badge {
                background: #10b981;
                color: #052e16;
                font-weight: 900;
                padding: 7px 14px;
                border-radius: 6px;
                font-size: 16px;
                width: fit-content;
            }
            h1 { font-size: 34px; font-weight: 900; color: #ffffff; line-height: 1.1; }
            p { font-size: 18px; color: #f1f5f9; line-height: 1.35; font-weight: 600; }
            .price-row {
                display: flex;
                justify-content: space-between;
                align-items: center;
                border-top: 2px solid #475569;
                padding-top: 10px;
                font-size: 21px;
                font-weight: 800;
                color: #ffffff;
            }
            .price { font-size: 40px; font-weight: 900; color: #38bdf8; }
            .btn-pay {
                width: 100%;
                background: #2563eb;
                color: #ffffff;
                border: none;
                padding: 14px;
                font-size: 22px;
                font-weight: 900;
                border-radius: 8px;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <div class="badge">VERIFIED ENTERPRISE PLAN</div>
            <h1>Cloud Sentinel Pro</h1>
            <p>Deterministic Zero-LLM QA &amp; Automated Regression Suite for High-Availability Teams.</p>
            <div class="price-row">
                <span>Annual License</span>
                <span class="price">&#8377;24,999</span>
            </div>
            <button class="btn-pay">Confirm &amp; Pay Now</button>
        </div>
    </body>
    </html>
    """


@app.get("/ui-v2", response_class=HTMLResponse)
async def regressed_ui():
    """Regressed UI (Version 2.0) - Simulated CSS Drift, Layout Shift & Broken Button"""
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Enterprise Checkout - v2.0 (Regressed)</title>
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; font-family: Arial, sans-serif; }
            html, body { background-color: #1e293b; color: #ffffff; width: 420px; height: 330px; overflow: hidden; }
            .card {
                background: #1e293b;
                border: 5px solid #fbbf24;
                padding: 18px 20px;
                width: 420px;
                height: 330px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                position: relative;
            }
            .badge {
                background: #475569;
                color: #94a3b8;
                font-weight: 900;
                padding: 7px 14px;
                border-radius: 6px;
                font-size: 16px;
                width: fit-content;
                margin-left: 75px;
            }
            h1 { font-size: 34px; font-weight: 900; color: #ffffff; line-height: 1.1; }
            p { font-size: 18px; color: #f1f5f9; line-height: 1.35; font-weight: 600; }
            .price-row {
                display: flex;
                justify-content: space-between;
                align-items: center;
                border-top: 2px solid #475569;
                padding-top: 10px;
                font-size: 21px;
                font-weight: 800;
                color: #ffffff;
            }
            .price { font-size: 40px; font-weight: 900; color: #ef4444; transform: translateY(-18px); }
            .btn-pay {
                width: 65%;
                background: #0f172a;
                color: #64748b;
                border: 2px dashed #ef4444;
                padding: 14px;
                font-size: 22px;
                font-weight: 900;
                border-radius: 8px;
                margin-left: 135px;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <div class="badge">VERIFIED ENTERPRISE PLAN</div>
            <h1>Cloud Sentinel Pro</h1>
            <p>Deterministic Zero-LLM QA &amp; Automated Regression Suite for High-Availability Teams.</p>
            <div class="price-row">
                <span>Annual License</span>
                <span class="price">&#8377;24,999</span>
            </div>
            <button class="btn-pay">Confirm &amp; Pay Now</button>
        </div>
    </body>
    </html>
    """