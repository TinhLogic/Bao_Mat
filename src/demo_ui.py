# -*- coding: utf-8 -*-
"""UI layer (HTML renderers, SVG icons, static HTML fragments, CSS, and modal JS)
for the SeMalBERT + AES-256-GCM Gradio Web Demo (Cell 7).

This module depends only on the Python standard library so it can be imported
and tested independently of PyTorch, Transformers, or Gradio.
"""

import html as _html

__all__ = [
    "WIZARD_STEPS",
    "MODAL_STEP_META",
    "TOPNAV_HTML",
    "HERO_HTML",
    "FOOTER_HTML",
    "CUSTOM_CSS",
    "MODAL_A11Y_JS",
    "default_wizard_state",
    "clone_wizard_state",
    "format_launch_cta",
    "render_modal_header",
    "render_overview_board",
    "render_progress_bar",
    "render_status_card",
    "render_sample_meta",
    "render_verify_card",
    "render_verdict_card",
    "render_metrics_grid",
    "render_client_encryption_diagram",
    "render_network_transit_diagram",
    "render_tunnel_banner",
]

# ============================================================
# 1. SVG ICONS (UNIFIED 16px, 1.5px STROKE)
# ============================================================
_SVG_BRAND = (
    '<svg class="cl-brand-mark" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6l7-3z"/>'
    '<rect x="9.5" y="10.5" width="5" height="4.5" rx="1"/>'
    '<path d="M10.5 10.5V9a1.5 1.5 0 0 1 3 0v1.5"/></svg>'
)
_SVG_CHECK = (
    '<svg class="cl-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<polyline points="20 6 9 17 4 12"/></svg>'
)
_SVG_ALERT = (
    '<svg class="cl-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="9"/><line x1="12" y1="8" x2="12" y2="12"/>'
    '<line x1="12" y1="16" x2="12.01" y2="16"/></svg>'
)
_SVG_X = (
    '<svg class="cl-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="9"/><line x1="15" y1="9" x2="9" y2="15"/>'
    '<line x1="9" y1="9" x2="15" y2="15"/></svg>'
)
_SVG_SHIELD = (
    '<svg class="cl-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M12 21s7-3.5 7-9V6l-7-3-7 3v6c0 5.5 7 9 7 9z"/></svg>'
)
_SVG_CLOCK = (
    '<svg class="cl-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15.5 14"/></svg>'
)
_SVG_LAPTOP = (
    '<svg class="cl-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="3" y="4" width="18" height="12" rx="2"/><line x1="2" y1="20" x2="22" y2="20"/></svg>'
)
_SVG_GLOBE = (
    '<svg class="cl-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="9"/><line x1="3" y1="12" x2="21" y2="12"/>'
    '<path d="M12 3a14 14 0 0 1 3.6 9 14 14 0 0 1-3.6 9 14 14 0 0 1-3.6-9A14 14 0 0 1 12 3z"/></svg>'
)
_SVG_SERVER = (
    '<svg class="cl-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="3" y="4" width="18" height="6.5" rx="1.5"/><rect x="3" y="13.5" width="18" height="6.5" rx="1.5"/>'
    '<line x1="7" y1="7.25" x2="7.01" y2="7.25"/><line x1="7" y1="16.75" x2="7.01" y2="16.75"/></svg>'
)
_SVG_ARROW = (
    '<svg class="cl-icon cl-flow-arrow-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<line x1="5" y1="12" x2="19" y2="12"/><polyline points="13 6 19 12 13 18"/></svg>'
)

# ============================================================
# 2. WIZARD METADATA & STATE HELPERS
# ============================================================
WIZARD_STEPS = [
    (1, "Chọn mẫu", "Tập test EMBER2024"),
    (2, "Mã hóa AES-GCM", "Tại máy gửi"),
    (3, "Truyền qua mạng", "Thử nghiệm MITM"),
    (4, "Giải mã & dự đoán", "Xác thực + SeMalBERT")
]

MODAL_STEP_META = {
    1: (
        "Bước 1 / 4",
        "Chọn mẫu kiểm tra",
        "Chọn một mẫu Win32 từ tập test EMBER2024 để lấy chuỗi API"
    ),
    2: (
        "Bước 2 / 4",
        "Mã hóa tại máy gửi",
        "Chuỗi API được băm SHA-256 và mã hóa AES-256-GCM trước khi gửi đi"
    ),
    3: (
        "Bước 3 / 4",
        "Truyền gói tin qua mạng",
        "Gửi nguyên bản sang máy chủ hoặc thử sửa một byte để giả lập tấn công MITM"
    ),
    4: (
        "Bước 4 / 4",
        "Xác thực và phân loại",
        "Máy chủ kiểm tra Auth Tag, đối chiếu SHA-256 rồi mới chạy SeMalBERT"
    )
}


def default_wizard_state():
    return {
        "current_step": 1,
        "max_step": 1,
        "modal_open": False,
        "sample_name": None,
        "sample_label": None,
        "api_count": 0,
        "encrypted": False,
        "total_bytes": 0,
        "transit_state": "idle",
        "transit_note": "",
        "verdict_state": "idle",
        "verdict_note": "",
        "confidence": None,
        "pb_note": "Bước 1/4: Chọn một mẫu từ tập test EMBER2024 để bắt đầu",
        "pb_tone": "active"
    }


def clone_wizard_state(state):
    base = default_wizard_state()
    if isinstance(state, dict):
        base.update(state)
    return base


def format_launch_cta(state):
    cur = int(state.get("current_step", 1))
    max_step = int(state.get("max_step", 1))
    verdict = state.get("verdict_state", "idle")
    if verdict != "idle" and max_step >= 4:
        return "Xem lại kết quả (Bước 4) →"
    if state.get("sample_name") or max_step > 1:
        return f"Tiếp tục Bước {cur} →"
    return "Bắt đầu mô phỏng →"


# ============================================================
# 3. STATIC HTML FRAGMENTS
# ============================================================
TOPNAV_HTML = (
    '<header class="cl-topnav">'
    '<div class="cl-brand">'
    f'{_SVG_BRAND}'
    '<span>SeMalBERT Security Lab</span>'
    '</div>'
    '<div class="cl-nav-spec" aria-label="Thông số kỹ thuật phòng lab">'
    '<span>EMBER2024 Win32</span>'
    '<span class="cl-sep" aria-hidden="true">/</span>'
    '<span>AES-256-GCM</span>'
    '<span class="cl-sep" aria-hidden="true">/</span>'
    '<span>SHA-256</span>'
    '</div>'
    '</header>'
)

HERO_HTML = (
    '<div class="cl-hero-head">'
    '<div class="cl-step-kicker">Mô phỏng bảo mật đường truyền &amp; phân loại mã độc</div>'
    '<h1 class="cl-hero-title">Phát hiện mã độc qua kênh mã hóa AES-256-GCM</h1>'
    '<p class="cl-hero-desc">'
    'Mô phỏng đầy đủ 4 bước từ lấy chuỗi API Win32, mã hóa AES-256-GCM kèm SHA-256, '
    'giả lập sửa gói tin trên đường truyền cho tới giải mã và phân loại bằng SeMalBERT.'
    '</p>'
    '<div class="cl-spec-strip" aria-label="Cấu trúc luồng xử lý">'
    '<span class="cl-spec-item"><span class="cl-keycap">01</span> Chuỗi API Win32</span>'
    '<span class="cl-spec-arrow" aria-hidden="true">→</span>'
    '<span class="cl-spec-item"><span class="cl-keycap">02</span> Nonce 12B · Ciphertext · Tag 16B</span>'
    '<span class="cl-spec-arrow" aria-hidden="true">→</span>'
    '<span class="cl-spec-item"><span class="cl-keycap">03</span> Kiểm tra sửa gói tin</span>'
    '<span class="cl-spec-arrow" aria-hidden="true">→</span>'
    '<span class="cl-spec-item"><span class="cl-keycap">04</span> Phân loại SeMalBERT</span>'
    '</div>'
    '</div>'
)

FOOTER_HTML = (
    '<footer class="cl-footer">'
    '<div class="cl-footer-brand">'
    f'{_SVG_BRAND}'
    '<span>SeMalBERT Security Lab</span>'
    '</div>'
    '<div class="cl-footer-meta">GCOS101 · Bảo Mật Hệ Thống Thông Tin Hiện Đại · AES-256-GCM · SHA-256</div>'
    '</footer>'
)


# ============================================================
# 4. DYNAMIC HTML RENDER HELPERS
# ============================================================
def render_modal_header(active_step):
    kicker, title, desc = MODAL_STEP_META.get(active_step, MODAL_STEP_META[1])
    return (
        '<div class="cl-modal-head-copy">'
        f'<div class="cl-step-kicker cl-mono">{_html.escape(kicker)}</div>'
        f'<h2 id="cl-modal-title" class="cl-modal-title">{_html.escape(title)}</h2>'
        f'<p id="cl-modal-desc" class="cl-modal-desc">{_html.escape(desc)}</p>'
        '</div>'
    )


def render_overview_board(state):
    cur = int(state.get("current_step", 1))
    max_step = int(state.get("max_step", 1))
    sample_name = state.get("sample_name")
    sample_label = state.get("sample_label")
    api_count = int(state.get("api_count", 0) or 0)
    encrypted = bool(state.get("encrypted"))
    total_bytes = int(state.get("total_bytes", 0) or 0)
    transit_state = state.get("transit_state", "idle")
    verdict_state = state.get("verdict_state", "idle")
    confidence = state.get("confidence")

    if sample_name:
        s1_pill = ("success", "Đã nạp mẫu")
        s1_summary = f"{sample_name} ({api_count:,} API · {sample_label})"
    else:
        s1_pill = ("info", "Sẵn sàng")
        s1_summary = "Chọn 1 trong 30 mẫu Win32 từ tập test EMBER2024"

    if encrypted:
        s2_pill = ("success", "Đã mã hóa")
        s2_summary = f"Đã đóng gói {total_bytes:,} bytes (Nonce 12B + Ciphertext + Tag 16B)"
    elif sample_name:
        s2_pill = ("neutral", "Chờ mã hóa")
        s2_summary = "Sẵn sàng mã hóa chuỗi API bằng AES-256-GCM tại máy gửi"
    else:
        s2_pill = ("neutral", "Chờ Bước 1")
        s2_summary = "Tạo SHA-256 và mã hóa AES-256-GCM ngay tại máy gửi"

    if transit_state == "tampered":
        s3_pill = ("error", "Đã bị sửa")
        s3_summary = "Gói tin HEX trên mạng đã bị sửa — Bước 4 sẽ phát hiện và chặn"
    elif transit_state == "intact":
        s3_pill = ("info", "Nguyên vẹn")
        s3_summary = f"Gói tin {total_bytes:,} bytes đã đến máy chủ nguyên vẹn (có thể thử sửa MITM)"
    else:
        s3_pill = ("neutral", "Chờ Bước 2")
        s3_summary = "Gửi gói tin lên mạng hoặc thử sửa byte giả lập MITM"

    if verdict_state == "malware":
        s4_pill = ("error", "Malware")
        s4_summary = f"Hợp lệ · SeMalBERT dự đoán Malware ({float(confidence or 0):.2f}%)"
    elif verdict_state == "benign":
        s4_pill = ("success", "Benign")
        s4_summary = f"Hợp lệ · SeMalBERT dự đoán Benign ({float(confidence or 0):.2f}%)"
    elif verdict_state == "blocked":
        s4_pill = ("error", "Đã chặn")
        s4_summary = (state.get("verdict_note") or "Sai Auth Tag hoặc SHA-256 — máy chủ từ chối chạy SeMalBERT").rstrip(".")
    elif max_step >= 3:
        s4_pill = ("neutral", "Sẵn sàng")
        s4_summary = "Giải mã AES-256-GCM, kiểm tra SHA-256 và chạy SeMalBERT"
    else:
        s4_pill = ("neutral", "Chờ Bước 3")
        s4_summary = "Xác thực Auth Tag, kiểm tra SHA-256 và phân loại bằng SeMalBERT"

    cards_data = [
        (1, "01", "Máy gửi", "Chọn mẫu API", s1_pill, s1_summary),
        (2, "02", "AES-256-GCM", "Mã hóa gói tin", s2_pill, s2_summary),
        (3, "03", "Đường truyền", "Gửi & thử MITM", s3_pill, s3_summary),
        (4, "04", "Máy chủ", "Xác thực & SeMalBERT", s4_pill, s4_summary)
    ]

    cards_html = []
    for num, idx_code, scope, title, (pill_tone, pill_text), summary in cards_data:
        card_cls = "cl-ov-card"
        if num == cur:
            card_cls += " is-active"
        elif num <= max_step:
            card_cls += " is-unlocked"
        else:
            card_cls += " is-locked"
        cards_html.append(
            f'<article class="{card_cls}">'
            '<div class="cl-ov-top">'
            '<div class="cl-ov-id">'
            f'<span class="cl-keycap">{_html.escape(idx_code)}</span>'
            f'<span class="cl-ov-scope">{_html.escape(scope)}</span>'
            '</div>'
            f'<span class="cl-tag cl-tag-{pill_tone}">{_html.escape(pill_text)}</span>'
            '</div>'
            f'<h3 class="cl-ov-title">{_html.escape(title)}</h3>'
            f'<p class="cl-ov-desc">{_html.escape(summary)}</p>'
            '</article>'
        )

    return (
        '<section class="cl-ov-section" aria-label="Tổng quan 4 bước quy trình">'
        f'<div class="cl-ov-grid">{"".join(cards_html)}</div>'
        '</section>'
    )


def render_progress_bar(active_step, note="", tone="active"):
    ratio_map = {1: 0.0, 2: 0.3333, 3: 0.6667, 4: 1.0}
    scale_x = ratio_map.get(active_step, 0.0)
    fill_cls = "cl-pb-fill"
    if tone == "error":
        fill_cls += " is-error"
    elif tone == "success":
        fill_cls += " is-success"

    nodes = []
    for num, title, sub in WIZARD_STEPS:
        if tone == "error" and num == active_step:
            cls = "cl-pb-node is-error"
            badge_inner = _SVG_X
        elif tone == "success" and num == active_step:
            cls = "cl-pb-node is-done"
            badge_inner = _SVG_CHECK
        elif num < active_step:
            cls = "cl-pb-node is-done"
            badge_inner = _SVG_CHECK
        elif num == active_step:
            cls = "cl-pb-node is-current"
            badge_inner = f"{num:02d}"
        else:
            cls = "cl-pb-node"
            badge_inner = f"{num:02d}"
        nodes.append(
            f'<div class="{cls}">'
            f'<div class="cl-pb-dot">{badge_inner}</div>'
            '<div class="cl-pb-meta">'
            f'<span class="cl-pb-title">{_html.escape(title)}</span>'
            f'<span class="cl-pb-sub">{_html.escape(sub)}</span>'
            '</div>'
            '</div>'
        )

    note_html = (
        f'<div class="cl-pb-note">{_html.escape(str(note))}</div>'
        if note
        else ""
    )
    return (
        '<div class="cl-progress-card" role="progressbar" '
        f'aria-valuemin="1" aria-valuemax="4" aria-valuenow="{active_step}">'
        '<div class="cl-pb-track-wrap">'
        '<div class="cl-pb-track">'
        f'<div class="{fill_cls}" style="transform:scaleX({scale_x:.4f});"></div>'
        '</div>'
        f'<div class="cl-pb-nodes">{"".join(nodes)}</div>'
        '</div>'
        f'{note_html}'
        '</div>'
    )


def render_status_card(tone, badge, title, detail):
    safe_badge = _html.escape(str(badge))
    safe_title = _html.escape(str(title))
    safe_detail = _html.escape(str(detail))
    icon_map = {
        "neutral": _SVG_CLOCK,
        "info": _SVG_SHIELD,
        "success": _SVG_CHECK,
        "warning": _SVG_ALERT,
        "error": _SVG_X
    }
    icon = icon_map.get(tone, _SVG_CLOCK)
    return (
        f'<div class="cl-status cl-tone-{tone}" role="status" aria-live="polite">'
        '<div class="cl-status-head">'
        f'<span class="cl-tag cl-tag-{tone}">{icon}<span>{safe_badge}</span></span>'
        f'<span class="cl-status-title">{safe_title}</span>'
        '</div>'
        f'<p class="cl-status-detail">{safe_detail}</p>'
        '</div>'
    )


def render_sample_meta(sample_name=None, label_text=None, api_count=None):
    if not sample_name:
        return (
            '<div class="cl-meta-empty" role="status">'
            'Chọn một mẫu trong danh sách hoặc bấm <strong>Chọn ngẫu nhiên</strong> để xem chuỗi API'
            '</div>'
        )
    safe_name = _html.escape(str(sample_name))
    safe_label = _html.escape(str(label_text))
    label_tone = "error" if str(label_text).lower() == "malware" else "success"
    return (
        '<div class="cl-meta-grid">'
        '<div class="cl-meta-item"><span class="cl-meta-label">Mẫu</span>'
        f'<span class="cl-meta-val">{safe_name}</span></div>'
        '<div class="cl-meta-item"><span class="cl-meta-label">Tập dữ liệu</span>'
        '<span class="cl-meta-val">EMBER2024 Test</span></div>'
        '<div class="cl-meta-item"><span class="cl-meta-label">Nhãn gốc</span>'
        f'<span class="cl-tag cl-tag-{label_tone}">{safe_label}</span></div>'
        '<div class="cl-meta-item"><span class="cl-meta-label">Số hàm API</span>'
        f'<span class="cl-meta-val cl-num">{int(api_count):,}</span></div>'
        '</div>'
    )


def render_verify_card(state, detail=""):
    if state == "idle":
        return render_status_card(
            "neutral",
            "Chờ kiểm tra",
            "Chưa xác thực gói tin",
            "Máy chủ sẽ kiểm tra Auth Tag và SHA-256 trước khi chạy mô hình"
        )
    if state == "ok":
        checks = [
            "Auth Tag (GCM 128-bit) hợp lệ",
            "Giải mã AES-256-GCM thành công",
            "SHA-256 trùng khớp bản gốc",
            "Chuỗi API khôi phục nguyên vẹn"
        ]
        rows = "".join(f'<li>{_SVG_CHECK}<span>{c}</span></li>' for c in checks)
        return (
            '<div class="cl-verify cl-tone-success" role="status" aria-live="polite">'
            '<div class="cl-status-head">'
            f'<span class="cl-tag cl-tag-success">{_SVG_CHECK}<span>Hợp lệ</span></span>'
            '<span class="cl-status-title">Gói tin toàn vẹn</span>'
            '</div>'
            f'<ul class="cl-checklist">{rows}</ul>'
            '</div>'
        )
    return render_status_card("error", "Từ chối", "Xác thực thất bại", detail)


def render_verdict_card(state, detail=""):
    if state == "idle":
        return render_status_card(
            "neutral",
            "Chờ kết quả",
            "Chưa chạy SeMalBERT",
            "Mô hình chỉ chạy sau khi gói tin vượt qua kiểm tra Auth Tag và SHA-256"
        )
    if state == "malware":
        return (
            '<div class="cl-verdict cl-verdict-malware" role="status" aria-live="polite">'
            '<div class="cl-verdict-eyebrow">Kết quả SeMalBERT</div>'
            '<div class="cl-verdict-title">Phát hiện mã độc — Malware</div>'
            '<p class="cl-verdict-desc">Chuỗi API có dấu hiệu hành vi của phần mềm độc hại</p>'
            '</div>'
        )
    if state == "benign":
        return (
            '<div class="cl-verdict cl-verdict-benign" role="status" aria-live="polite">'
            '<div class="cl-verdict-eyebrow">Kết quả SeMalBERT</div>'
            '<div class="cl-verdict-title">Tệp an toàn — Benign</div>'
            '<p class="cl-verdict-desc">Chuỗi API phù hợp với phần mềm thông thường</p>'
            '</div>'
        )
    safe_detail = _html.escape(str(detail or "Gói tin không hợp lệ nên máy chủ bỏ qua bước phân loại"))
    return (
        '<div class="cl-verdict cl-verdict-blocked" role="status" aria-live="polite">'
        '<div class="cl-verdict-eyebrow">Đã chặn suy luận</div>'
        '<div class="cl-verdict-title">Không chạy SeMalBERT</div>'
        f'<p class="cl-verdict-desc">{safe_detail}</p>'
        '</div>'
    )


def render_metrics_grid(benign_pct=None, malware_pct=None, confidence_pct=None):
    if benign_pct is None or malware_pct is None or confidence_pct is None:
        return (
            '<div class="cl-metrics-wrap">'
            '<div class="cl-metrics-grid">'
            '<div class="cl-metric-box"><span class="cl-meta-label">Xác suất Benign</span>'
            '<span class="cl-metric-val">—</span></div>'
            '<div class="cl-metric-box"><span class="cl-meta-label">Xác suất Malware</span>'
            '<span class="cl-metric-val">—</span></div>'
            '<div class="cl-metric-box"><span class="cl-meta-label">Độ tin cậy</span>'
            '<span class="cl-metric-val">—</span></div>'
            '</div>'
            '</div>'
        )
    b_val = max(0.0, min(100.0, float(benign_pct)))
    m_val = max(0.0, min(100.0, float(malware_pct)))
    c_val = max(0.0, min(100.0, float(confidence_pct)))
    total = b_val + m_val
    b_share = (b_val / total * 100.0) if total > 0 else 50.0
    m_share = 100.0 - b_share
    dominant_cls = "is-malware" if m_val >= b_val else "is-benign"
    return (
        '<div class="cl-metrics-wrap">'
        '<div class="cl-prob-panel" aria-label="Phân bổ xác suất Benign và Malware">'
        '<div class="cl-prob-head">'
        '<span class="cl-prob-legend"><span class="cl-dot is-benign"></span>Benign '
        f'<span class="cl-num">{b_val:.2f}%</span></span>'
        '<span class="cl-prob-legend"><span class="cl-dot is-malware"></span>Malware '
        f'<span class="cl-num">{m_val:.2f}%</span></span>'
        '</div>'
        '<div class="cl-stacked-bar" role="img" '
        f'aria-label="Benign {b_val:.2f}%, Malware {m_val:.2f}%">'
        f'<div class="cl-stacked-seg is-benign" style="width:{b_share:.2f}%;"></div>'
        f'<div class="cl-stacked-seg is-malware" style="width:{m_share:.2f}%;"></div>'
        '</div>'
        '</div>'
        '<div class="cl-metrics-grid">'
        '<div class="cl-metric-box">'
        '<span class="cl-meta-label">Xác suất Benign</span>'
        f'<span class="cl-metric-val">{b_val:.2f}%</span>'
        '</div>'
        '<div class="cl-metric-box">'
        '<span class="cl-meta-label">Xác suất Malware</span>'
        f'<span class="cl-metric-val">{m_val:.2f}%</span>'
        '</div>'
        f'<div class="cl-metric-box cl-metric-focus {dominant_cls}">'
        '<span class="cl-meta-label">Độ tin cậy</span>'
        f'<span class="cl-metric-val">{c_val:.2f}%</span>'
        '</div>'
        '</div>'
        '</div>'
    )


def render_client_encryption_diagram(
    sample_name=None, api_count=0, plain_bytes=0, cipher_bytes=0, total_bytes=0
):
    if not sample_name:
        return render_status_card(
            "neutral",
            "Chờ mã hóa",
            "Máy gửi chưa đóng gói dữ liệu",
            "Chọn một mẫu ở Bước 1 để mã hóa AES-256-GCM"
        )
    safe_name = _html.escape(str(sample_name))
    return (
        '<div class="cl-flow-box" role="status" aria-live="polite">'
        '<div class="cl-actor-strip">'
        '<div class="cl-actor is-active">'
        f'<div class="cl-actor-top">{_SVG_LAPTOP}<span class="cl-actor-role">Máy gửi</span></div>'
        '<div class="cl-actor-state">Mã hóa bằng khóa AES-256</div>'
        '</div>'
        f'<div class="cl-flow-conn">{_SVG_ARROW}<span>Chuẩn bị gửi</span></div>'
        '<div class="cl-actor is-muted">'
        f'<div class="cl-actor-top">{_SVG_GLOBE}<span class="cl-actor-role">Đường truyền</span></div>'
        '<div class="cl-actor-state">Chưa gửi gói tin</div>'
        '</div>'
        f'<div class="cl-flow-conn">{_SVG_ARROW}<span>Chờ nhận</span></div>'
        '<div class="cl-actor is-muted">'
        f'<div class="cl-actor-top">{_SVG_SERVER}<span class="cl-actor-role">Máy chủ</span></div>'
        '<div class="cl-actor-state">Chưa nhận dữ liệu</div>'
        '</div>'
        '</div>'
        '<div class="cl-transform-grid">'
        '<div class="cl-transform-col">'
        '<div class="cl-transform-kicker">Dữ liệu gốc tại máy gửi</div>'
        f'<div class="cl-transform-main">{safe_name} · <span class="cl-num">{int(api_count):,} API</span> '
        f'(<span class="cl-num">{int(plain_bytes):,} B</span>)</div>'
        '<div class="cl-transform-note">Tính SHA-256 để đối chiếu sau giải mã. Plaintext không gửi qua mạng.</div>'
        '</div>'
        '<div class="cl-transform-col is-dark">'
        f'<div class="cl-transform-kicker">Gói tin AES-256-GCM (<span class="cl-num">{int(total_bytes):,} bytes</span>)</div>'
        '<div class="cl-packet-bar" aria-label="Cấu trúc gói tin gồm Nonce 12B, Ciphertext và Auth Tag 16B">'
        '<span class="cl-pkt-seg is-nonce">Nonce · 12B</span>'
        f'<span class="cl-pkt-seg is-cipher">Ciphertext · {int(cipher_bytes):,}B</span>'
        '<span class="cl-pkt-seg is-tag">Auth Tag · 16B</span>'
        '</div>'
        '<div class="cl-transform-note">Chỉ 3 phần dữ liệu đã mã hóa này được gửi lên mạng ở Bước 3</div>'
        '</div>'
        '</div>'
        '</div>'
    )


def render_network_transit_diagram(state="idle", total_bytes=0, detail=""):
    if state == "idle":
        return render_status_card(
            "neutral",
            "Chờ gửi",
            "Chưa có gói tin trên đường truyền",
            "Mã hóa dữ liệu ở Bước 2 trước khi gửi lên mạng"
        )

    is_tampered = state == "tampered"
    mid_cls = "cl-actor is-danger" if is_tampered else "cl-actor is-active"
    srv_cls = "cl-actor is-warn" if is_tampered else "cl-actor is-ready"
    arrow2_cls = "cl-flow-conn is-danger" if is_tampered else "cl-flow-conn is-ok"
    mid_badge = "Đã bị sửa (MITM)" if is_tampered else "Nguyên vẹn"
    mid_tag_cls = "cl-tag cl-tag-error" if is_tampered else "cl-tag cl-tag-info"
    mid_text = (
        _html.escape(str(detail))
        if is_tampered and detail
        else "Bên nghe lén chỉ thấy chuỗi HEX, không có khóa AES-256 nên không đọc được nội dung"
    )
    srv_text = (
        "Đã nhận gói tin bị sửa — Bước 4 sẽ phát hiện sai Auth Tag và chặn"
        if is_tampered
        else f"Đã nhận {int(total_bytes):,} bytes (chưa giải mã), sẵn sàng xác thực ở Bước 4"
    )
    arrow2_label = "Gói tin bị sửa" if is_tampered else "Đến máy chủ"

    return (
        '<div class="cl-flow-box" role="status" aria-live="polite">'
        '<div class="cl-actor-strip">'
        '<div class="cl-actor is-done">'
        f'<div class="cl-actor-top">{_SVG_LAPTOP}<span class="cl-actor-role">1. Máy gửi</span></div>'
        f'<div class="cl-actor-state">Đã gửi gói tin mã hóa (<span class="cl-num">{int(total_bytes):,} B</span>)</div>'
        '</div>'
        f'<div class="cl-flow-conn is-ok">{_SVG_ARROW}<span>Gửi lên mạng</span></div>'
        f'<div class="{mid_cls}">'
        f'<div class="cl-actor-top">{_SVG_GLOBE}<span class="cl-actor-role">2. Đường truyền</span></div>'
        f'<div class="cl-actor-badge"><span class="{mid_tag_cls}">{mid_badge}</span></div>'
        f'<div class="cl-actor-state">{mid_text}</div>'
        '</div>'
        f'<div class="{arrow2_cls}">{_SVG_ARROW}<span>{arrow2_label}</span></div>'
        f'<div class="{srv_cls}">'
        f'<div class="cl-actor-top">{_SVG_SERVER}<span class="cl-actor-role">3. Máy chủ</span></div>'
        f'<div class="cl-actor-state">{srv_text}</div>'
        '</div>'
        '</div>'
        '</div>'
    )


def render_tunnel_banner(public_url):
    safe_url = _html.escape(str(public_url), quote=True)
    return (
        f'<div style="padding:16px 20px;border-radius:12px;background:#ffffff;'
        f'border:1px solid rgba(17,24,39,0.09);color:#111827;'
        f'font-family:\'IBM Plex Sans\',-apple-system,sans-serif;font-size:14px;">'
        f'<strong>Web Demo (Cloudflare Quick Tunnel):</strong> '
        f'<a href="{safe_url}" target="_blank" rel="noopener noreferrer" '
        f'style="color:#1d4ed8;font-weight:500;text-decoration:underline;">'
        f'{safe_url}</a></div>'
    )


# ============================================================
# 5. CSS & MODAL ACCESSIBILITY JS (FORENSIC SECURITY LAB)
# ============================================================
CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap');

:root {
    --cl-canvas: #f5f7fa;
    --cl-surface: #ffffff;
    --cl-surface-raised: #eef1f6;
    --cl-surface-dark: #111318;
    --cl-surface-dark-elevated: #232833;
    --cl-hairline: rgba(17, 24, 39, 0.09);
    --cl-hairline-strong: rgba(17, 24, 39, 0.16);

    --cl-text-primary: #111827;
    --cl-text-secondary: #475569;
    --cl-text-muted: #526074;
    --cl-on-dark: #eef1f6;
    --cl-on-dark-muted: #94a3b8;

    --cl-accent: #1d4ed8;
    --cl-accent-hover: #1e40af;
    --cl-accent-soft: rgba(29, 78, 216, 0.08);
    --cl-on-accent: #ffffff;

    --cl-positive: #15803d;
    --cl-positive-bg: #f0fdf4;
    --cl-positive-border: rgba(21, 128, 61, 0.24);
    --cl-warning: #9a5b13;
    --cl-warning-bg: #fffbeb;
    --cl-warning-border: rgba(154, 91, 19, 0.24);
    --cl-negative: #b91c1c;
    --cl-negative-bg: #fef2f2;
    --cl-negative-border: rgba(185, 28, 28, 0.24);

    --cl-font-sans: 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    --cl-font-mono: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace;

    --cl-radius-xs: 4px;
    --cl-radius-sm: 8px;
    --cl-radius-md: 12px;
    --cl-radius-lg: 16px;

    --cl-ease: cubic-bezier(0.22, 1, 0.36, 1);
    --cl-dur-fast: 160ms;
    --cl-dur-enter: 240ms;
}

body, .gradio-container {
    background: var(--cl-canvas) !important;
    color: var(--cl-text-primary) !important;
    font-family: var(--cl-font-sans) !important;
    -webkit-font-smoothing: antialiased;
}

.gradio-container {
    max-width: 1024px !important;
    margin: 0 auto !important;
    padding: 0 !important;
}

/* Override Gradio .prose * color rule on inline SVG paths and dark/colored UI elements */
.cl-icon *,
.cl-brand-mark * {
    color: inherit !important;
}

/* Hide Gradio built-in footer only — keep custom .cl-footer visible */
.gradio-container footer:not(.cl-footer) {
    display: none !important;
}

/* Shared Mono / Signature Keycap */
.cl-mono, .cl-num {
    font-family: var(--cl-font-mono);
    font-variant-numeric: tabular-nums;
}

.cl-keycap {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 24px;
    height: 20px;
    padding: 0 4px;
    border-radius: var(--cl-radius-xs);
    background: var(--cl-surface-raised);
    border: 1px solid var(--cl-hairline);
    color: var(--cl-text-secondary);
    font-family: var(--cl-font-mono);
    font-size: 12px;
    font-weight: 500;
    line-height: 16px;
    font-variant-numeric: tabular-nums;
}

/* Unified Icon Geometry */
.cl-icon {
    width: 16px;
    height: 16px;
    flex-shrink: 0;
}

.cl-brand-mark {
    width: 20px;
    height: 20px;
    color: var(--cl-accent);
    flex-shrink: 0;
}

/* Quiet Top Navigation */
.cl-topnav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    min-height: 60px;
    padding: 12px 0;
    border-bottom: 1px solid var(--cl-hairline);
    margin-bottom: 24px;
    flex-wrap: wrap;
}

.cl-brand {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: var(--cl-text-primary);
    font-size: 16px;
    font-weight: 600;
    line-height: 24px;
}

.cl-nav-spec {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: var(--cl-text-muted);
    font-family: var(--cl-font-mono);
    font-size: 12px;
    font-weight: 400;
    line-height: 16px;
    flex-wrap: wrap;
}

.cl-sep {
    color: var(--cl-hairline-strong);
}

/* Dashboard Hero */
.cl-hero-card {
    background: var(--cl-surface) !important;
    border: 1px solid var(--cl-hairline) !important;
    border-radius: var(--cl-radius-lg) !important;
    padding: 24px !important;
    margin-bottom: 20px !important;
    box-shadow: 0 1px 2px rgba(17, 24, 39, 0.05) !important;
}

.cl-hero-head {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.cl-step-kicker {
    font-size: 12px;
    font-weight: 500;
    line-height: 16px;
    color: var(--cl-accent);
}

.cl-hero-title {
    font-family: var(--cl-font-sans) !important;
    font-size: 32px !important;
    font-weight: 500 !important;
    line-height: 1.15 !important;
    letter-spacing: -0.02em !important;
    color: var(--cl-text-primary) !important;
    margin: 0 !important;
}

.cl-hero-desc {
    font-size: 14px;
    line-height: 22px;
    color: var(--cl-text-secondary);
    margin: 0;
    max-width: 68ch;
}

.cl-spec-strip {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin-top: 8px;
    padding: 12px 16px;
    background: var(--cl-canvas);
    border: 1px solid var(--cl-hairline);
    border-radius: var(--cl-radius-sm);
    font-family: var(--cl-font-mono);
    font-size: 12px;
    line-height: 16px;
    color: var(--cl-text-secondary);
}

.cl-spec-item {
    display: inline-flex;
    align-items: center;
    gap: 8px;
}

.cl-spec-arrow {
    color: var(--cl-text-muted);
}

.cl-hero-actions {
    margin-top: 16px !important;
    gap: 12px !important;
    align-items: center !important;
    justify-content: flex-start !important;
}

/* 4-Step Pipeline Overview */
.cl-ov-section {
    margin: 0 0 12px 0;
}

.cl-ov-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
}

.cl-ov-card {
    background: var(--cl-surface);
    border: 1px solid var(--cl-hairline);
    border-radius: var(--cl-radius-md);
    padding: 16px 20px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    box-shadow: 0 1px 2px rgba(17, 24, 39, 0.04);
    transition: border-color var(--cl-dur-fast) var(--cl-ease), background-color var(--cl-dur-fast) var(--cl-ease);
}

.cl-ov-card.is-active {
    border-color: var(--cl-accent);
    background: var(--cl-surface);
}

.cl-ov-card.is-active .cl-keycap {
    background: var(--cl-accent);
    border-color: var(--cl-accent);
    color: var(--cl-on-accent) !important;
}

.cl-ov-card.is-unlocked {
    background: var(--cl-surface);
}

.cl-ov-card.is-locked {
    background: var(--cl-canvas);
    border-color: var(--cl-hairline);
}

.cl-ov-card.is-locked .cl-ov-title,
.cl-ov-card.is-locked .cl-ov-desc {
    color: var(--cl-text-muted);
}

.cl-ov-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    flex-wrap: wrap;
}

.cl-ov-id {
    display: inline-flex;
    align-items: center;
    gap: 8px;
}

.cl-ov-scope {
    font-size: 12px;
    font-weight: 500;
    line-height: 16px;
    color: var(--cl-text-muted);
}

.cl-ov-title {
    font-family: var(--cl-font-sans);
    font-size: 16px;
    font-weight: 600;
    line-height: 24px;
    color: var(--cl-text-primary);
    margin: 0;
}

.cl-ov-desc {
    margin: 0;
    font-size: 13px;
    line-height: 20px;
    color: var(--cl-text-secondary);
}

.cl-jump-bar {
    display: grid !important;
    grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
    gap: 12px !important;
    margin-bottom: 24px !important;
}

.cl-jump-btn button {
    min-height: 40px !important;
    font-size: 13px !important;
}

.cl-jump-btn button:disabled {
    opacity: 0.48 !important;
    cursor: not-allowed !important;
}

/* Status Tags (Crisp 4px Technical Radius, No Pills) */
.cl-tag {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 4px 8px;
    border-radius: var(--cl-radius-xs);
    font-size: 12px;
    font-weight: 500;
    line-height: 16px;
    width: fit-content;
    border: 1px solid transparent;
}

.cl-tag .cl-icon {
    width: 14px;
    height: 14px;
}

.cl-tag-neutral {
    background: var(--cl-surface-raised);
    border-color: var(--cl-hairline);
    color: var(--cl-text-secondary) !important;
}

.cl-tag-info {
    background: var(--cl-accent-soft);
    border-color: rgba(29, 78, 216, 0.20);
    color: var(--cl-accent) !important;
}

.cl-tag-success {
    background: var(--cl-positive-bg);
    border-color: var(--cl-positive-border);
    color: var(--cl-positive) !important;
}

.cl-tag-warning {
    background: var(--cl-warning-bg);
    border-color: var(--cl-warning-border);
    color: var(--cl-warning) !important;
}

.cl-tag-error {
    background: var(--cl-negative-bg);
    border-color: var(--cl-negative-border);
    color: var(--cl-negative) !important;
}

.cl-tag span,
.cl-tag svg {
    color: inherit !important;
}

/* Multi-step Progress Bar (GPU Transform Only) */
.cl-progress-card {
    background: var(--cl-canvas);
    border: 1px solid var(--cl-hairline);
    border-radius: var(--cl-radius-sm);
    padding: 16px 20px;
    margin-bottom: 16px;
}

.cl-pb-track-wrap {
    position: relative;
}

.cl-pb-track {
    position: absolute;
    top: 15px;
    left: 12%;
    right: 12%;
    height: 2px;
    background: var(--cl-hairline-strong);
    overflow: hidden;
    z-index: 0;
}

.cl-pb-fill {
    width: 100%;
    height: 100%;
    background: var(--cl-accent);
    transform-origin: left center;
    transition: transform var(--cl-dur-enter) var(--cl-ease), background-color var(--cl-dur-fast) var(--cl-ease);
}

.cl-pb-fill.is-success {
    background: var(--cl-positive);
}

.cl-pb-fill.is-error {
    background: var(--cl-negative);
}

.cl-pb-nodes {
    position: relative;
    z-index: 1;
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 8px;
}

.cl-pb-node {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 8px;
}

.cl-pb-dot {
    width: 32px;
    height: 32px;
    border-radius: var(--cl-radius-sm);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-family: var(--cl-font-mono);
    font-size: 12px;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
    background: var(--cl-surface);
    color: var(--cl-text-muted);
    border: 1px solid var(--cl-hairline-strong);
    transition: background-color var(--cl-dur-fast) var(--cl-ease),
                border-color var(--cl-dur-fast) var(--cl-ease),
                color var(--cl-dur-fast) var(--cl-ease);
}

.cl-pb-node.is-current .cl-pb-dot {
    background: var(--cl-accent);
    color: var(--cl-on-accent) !important;
    border-color: var(--cl-accent);
}

.cl-pb-node.is-done .cl-pb-dot {
    background: var(--cl-surface-dark);
    color: var(--cl-on-dark) !important;
    border-color: var(--cl-surface-dark);
}

.cl-pb-node.is-error .cl-pb-dot {
    background: var(--cl-negative);
    color: var(--cl-on-accent) !important;
    border-color: var(--cl-negative);
}

.cl-pb-dot svg {
    color: inherit !important;
}

.cl-pb-meta {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.cl-pb-title {
    font-size: 13px;
    font-weight: 500;
    line-height: 16px;
    color: var(--cl-text-muted);
}

.cl-pb-node.is-current .cl-pb-title,
.cl-pb-node.is-done .cl-pb-title {
    color: var(--cl-text-primary);
}

.cl-pb-node.is-error .cl-pb-title {
    color: var(--cl-negative);
}

.cl-pb-sub {
    font-size: 12px;
    line-height: 16px;
    color: var(--cl-text-muted);
}

.cl-pb-note {
    margin-top: 12px;
    padding-top: 12px;
    border-top: 1px solid var(--cl-hairline);
    font-size: 13px;
    line-height: 20px;
    color: var(--cl-text-secondary);
    text-align: center;
}

/* Sample Metadata Grid */
.cl-meta-empty {
    padding: 12px 16px;
    border-radius: var(--cl-radius-sm);
    background: var(--cl-canvas);
    border: 1px solid var(--cl-hairline);
    color: var(--cl-text-secondary);
    font-size: 13px;
    line-height: 20px;
}

.cl-meta-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
}

.cl-meta-item {
    background: var(--cl-canvas);
    border: 1px solid var(--cl-hairline);
    border-radius: var(--cl-radius-sm);
    padding: 12px 16px;
    display: flex;
    flex-direction: column;
    gap: 4px;
    min-width: 0;
}

.cl-meta-label {
    font-size: 12px;
    font-weight: 400;
    line-height: 16px;
    color: var(--cl-text-muted);
}

.cl-meta-val {
    font-size: 14px;
    font-weight: 600;
    line-height: 20px;
    color: var(--cl-text-primary);
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}

/* Status Cards & Checklist */
.cl-status, .cl-verify {
    background: var(--cl-canvas);
    border: 1px solid var(--cl-hairline);
    border-radius: var(--cl-radius-sm);
    padding: 16px;
}

.cl-tone-success {
    background: var(--cl-positive-bg);
    border-color: var(--cl-positive-border);
}

.cl-tone-warning {
    background: var(--cl-warning-bg);
    border-color: var(--cl-warning-border);
}

.cl-tone-error {
    background: var(--cl-negative-bg);
    border-color: var(--cl-negative-border);
}

.cl-status-head {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 8px;
}

.cl-status-title {
    font-size: 14px;
    font-weight: 600;
    line-height: 20px;
    color: var(--cl-text-primary);
}

.cl-status-detail {
    margin: 0;
    font-size: 13px;
    line-height: 20px;
    color: var(--cl-text-secondary);
}

.cl-checklist {
    list-style: none;
    margin: 8px 0 0 0;
    padding: 0;
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px 16px;
}

.cl-checklist li {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 13px;
    line-height: 20px;
    color: var(--cl-text-primary);
}

.cl-checklist svg {
    color: var(--cl-positive) !important;
}

/* Moment 2: Forensic Verdict + Stacked Probability Bar */
.cl-verdict {
    border-radius: var(--cl-radius-md);
    padding: 20px;
    border: 1px solid var(--cl-hairline);
}

.cl-verdict-eyebrow {
    font-family: var(--cl-font-mono);
    font-size: 12px;
    font-weight: 500;
    line-height: 16px;
    margin-bottom: 4px;
}

.cl-verdict-title {
    font-family: var(--cl-font-sans);
    font-size: 24px;
    font-weight: 600;
    line-height: 1.2;
    letter-spacing: -0.02em;
    margin-bottom: 4px;
}

.cl-verdict-desc {
    margin: 0;
    font-size: 14px;
    line-height: 20px;
}

.cl-verdict-benign {
    background: var(--cl-positive-bg);
    border-color: var(--cl-positive-border);
    color: var(--cl-positive) !important;
}

.cl-verdict-benign .cl-verdict-eyebrow,
.cl-verdict-benign .cl-verdict-title {
    color: var(--cl-positive) !important;
}

.cl-verdict-benign .cl-verdict-desc {
    color: var(--cl-text-secondary) !important;
}

.cl-verdict-malware {
    background: var(--cl-negative-bg);
    border-color: var(--cl-negative-border);
    color: var(--cl-negative) !important;
}

.cl-verdict-malware .cl-verdict-eyebrow,
.cl-verdict-malware .cl-verdict-title {
    color: var(--cl-negative) !important;
}

.cl-verdict-malware .cl-verdict-desc {
    color: var(--cl-text-secondary) !important;
}

.cl-verdict-blocked {
    background: var(--cl-surface-dark);
    border-color: var(--cl-surface-dark);
    color: var(--cl-on-dark) !important;
}

.cl-verdict-blocked .cl-verdict-title {
    color: var(--cl-on-dark) !important;
}

.cl-verdict-blocked .cl-verdict-eyebrow {
    color: #fbbf24 !important;
}

.cl-verdict-blocked .cl-verdict-desc {
    color: var(--cl-on-dark-muted) !important;
}

.cl-metrics-wrap {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.cl-prob-panel {
    background: var(--cl-surface);
    border: 1px solid var(--cl-hairline);
    border-radius: var(--cl-radius-sm);
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.cl-prob-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    font-size: 13px;
    line-height: 20px;
    color: var(--cl-text-secondary);
}

.cl-prob-legend {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-weight: 500;
    color: var(--cl-text-primary);
}

.cl-dot {
    width: 8px;
    height: 8px;
    border-radius: 2px;
    flex-shrink: 0;
}

.cl-dot.is-benign { background: var(--cl-positive); }
.cl-dot.is-malware { background: var(--cl-negative); }

.cl-stacked-bar {
    display: flex;
    height: 8px;
    width: 100%;
    border-radius: var(--cl-radius-xs);
    overflow: hidden;
    background: var(--cl-surface-raised);
    gap: 2px;
}

.cl-stacked-seg {
    height: 100%;
}

.cl-stacked-seg.is-benign { background: var(--cl-positive); }
.cl-stacked-seg.is-malware { background: var(--cl-negative); }

.cl-metrics-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
}

.cl-metric-box {
    background: var(--cl-canvas);
    border: 1px solid var(--cl-hairline);
    border-radius: var(--cl-radius-sm);
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.cl-metric-box.cl-metric-focus.is-benign {
    border-color: var(--cl-positive-border);
    background: var(--cl-surface);
}

.cl-metric-box.cl-metric-focus.is-malware {
    border-color: var(--cl-negative-border);
    background: var(--cl-surface);
}

.cl-metric-val {
    font-family: var(--cl-font-mono);
    font-size: 24px;
    font-weight: 500;
    line-height: 32px;
    font-variant-numeric: tabular-nums;
    color: var(--cl-text-primary);
}

/* Moment 1: Client -> Network -> Server & AES-256-GCM Packet Anatomy */
.cl-flow-box {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.cl-actor-strip {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr) auto minmax(0, 1fr);
    gap: 8px;
    align-items: stretch;
}

.cl-actor {
    background: var(--cl-canvas);
    border: 1px solid var(--cl-hairline);
    border-radius: var(--cl-radius-sm);
    padding: 12px 16px;
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.cl-actor.is-active {
    background: var(--cl-surface);
    border-color: var(--cl-accent);
}

.cl-actor.is-done {
    background: var(--cl-positive-bg);
    border-color: var(--cl-positive-border);
}

.cl-actor.is-ready {
    background: var(--cl-surface);
    border-color: var(--cl-hairline-strong);
}

.cl-actor.is-danger {
    background: var(--cl-negative-bg);
    border-color: var(--cl-negative);
}

.cl-actor.is-warn {
    background: var(--cl-warning-bg);
    border-color: var(--cl-warning-border);
}

.cl-actor.is-muted {
    opacity: 0.64;
}

.cl-actor-top {
    display: flex;
    align-items: center;
    gap: 8px;
    color: var(--cl-text-primary);
}

.cl-actor-top .cl-icon {
    color: var(--cl-text-secondary);
}

.cl-actor.is-active .cl-actor-top .cl-icon { color: var(--cl-accent); }
.cl-actor.is-done .cl-actor-top .cl-icon { color: var(--cl-positive); }
.cl-actor.is-danger .cl-actor-top .cl-icon { color: var(--cl-negative); }

.cl-actor-role {
    font-size: 13px;
    font-weight: 600;
    line-height: 16px;
    color: var(--cl-text-primary);
}

.cl-actor-badge {
    display: flex;
}

.cl-actor-state {
    font-size: 13px;
    line-height: 20px;
    color: var(--cl-text-secondary);
}

.cl-flow-conn {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 4px;
    color: var(--cl-text-muted);
    font-size: 12px;
    font-weight: 400;
    line-height: 16px;
    padding: 0 4px;
    white-space: nowrap;
}

.cl-flow-conn.is-ok { color: var(--cl-positive) !important; }
.cl-flow-conn.is-danger { color: var(--cl-negative) !important; font-weight: 500; }
.cl-flow-conn span,
.cl-flow-conn svg {
    color: inherit !important;
}

.cl-transform-grid {
    display: grid;
    grid-template-columns: minmax(0, 1fr) minmax(0, 1.35fr);
    gap: 12px;
}

.cl-transform-col {
    background: var(--cl-canvas);
    border: 1px solid var(--cl-hairline);
    border-radius: var(--cl-radius-sm);
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.cl-transform-col.is-dark {
    background: var(--cl-surface-dark);
    border-color: var(--cl-surface-dark-elevated);
    color: var(--cl-on-dark);
}

.cl-transform-kicker {
    font-family: var(--cl-font-mono);
    font-size: 12px;
    font-weight: 500;
    line-height: 16px;
    color: var(--cl-text-muted);
}

.cl-transform-col.is-dark .cl-transform-kicker,
.cl-transform-col.is-dark .cl-transform-kicker .cl-num {
    color: var(--cl-on-dark-muted) !important;
}

.cl-transform-main {
    font-size: 14px;
    font-weight: 600;
    line-height: 20px;
    color: var(--cl-text-primary);
}

.cl-transform-note {
    font-size: 13px;
    line-height: 20px;
    color: var(--cl-text-secondary);
}

.cl-transform-col.is-dark .cl-transform-note {
    color: var(--cl-on-dark-muted) !important;
}

.cl-packet-bar {
    display: flex;
    gap: 4px;
    flex-wrap: wrap;
}

.cl-pkt-seg {
    font-family: var(--cl-font-mono);
    font-size: 12px;
    font-weight: 500;
    line-height: 16px;
    padding: 8px 12px;
    border-radius: var(--cl-radius-xs);
    font-variant-numeric: tabular-nums;
    border: 1px solid transparent;
}

.cl-pkt-seg.is-nonce {
    background: rgba(148, 163, 184, 0.14);
    border-color: rgba(148, 163, 184, 0.24);
    color: #e2e8f0 !important;
}

.cl-pkt-seg.is-cipher {
    background: rgba(59, 130, 246, 0.22);
    border-color: rgba(96, 165, 250, 0.36);
    color: #dbeafe !important;
    flex: 1;
    text-align: center;
}

.cl-pkt-seg.is-tag {
    background: rgba(52, 211, 153, 0.16);
    border-color: rgba(52, 211, 153, 0.30);
    color: #a7f3d0 !important;
}

/* Inputs & Dark HEX Code Windows */
.gradio-container label span, .gradio-container .block-info {
    font-family: var(--cl-font-sans) !important;
    color: var(--cl-text-secondary) !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}

.gradio-container input, .gradio-container textarea {
    background: var(--cl-surface) !important;
    color: var(--cl-text-primary) !important;
    border: 1px solid var(--cl-hairline-strong) !important;
    border-radius: var(--cl-radius-sm) !important;
    font-family: var(--cl-font-sans) !important;
    font-size: 14px !important;
    box-shadow: none !important;
    transition: border-color var(--cl-dur-fast) var(--cl-ease) !important;
}

.gradio-container input:focus-visible,
.gradio-container textarea:focus-visible,
.gradio-container button:focus-visible {
    outline: 2px solid var(--cl-accent) !important;
    outline-offset: 2px !important;
}

.gradio-container input:focus, .gradio-container textarea:focus {
    border-color: var(--cl-accent) !important;
    box-shadow: none !important;
}

.cl-code-box textarea {
    background: var(--cl-surface-dark) !important;
    color: var(--cl-on-dark) !important;
    border: 1px solid var(--cl-surface-dark-elevated) !important;
    border-radius: var(--cl-radius-sm) !important;
    font-family: var(--cl-font-mono) !important;
    font-size: 13px !important;
    line-height: 20px !important;
    word-break: break-all !important;
    padding: 12px 16px !important;
}

.cl-mono-input input, .cl-mono-input textarea {
    font-family: var(--cl-font-mono) !important;
    font-size: 13px !important;
    font-variant-numeric: tabular-nums !important;
}

/* Sample Selector Row & Dropdown */
.cl-sample-row {
    align-items: flex-end !important;
    gap: 12px !important;
    overflow: visible !important;
}

.cl-dropdown, .cl-dropdown > div, .cl-dropdown .wrap, .cl-dropdown .container {
    overflow: visible !important;
}

.cl-dropdown .wrap, .cl-dropdown .wrap-inner {
    background: var(--cl-surface) !important;
    border-radius: var(--cl-radius-sm) !important;
}

.cl-dropdown .wrap {
    border: 1px solid var(--cl-hairline-strong) !important;
    min-height: 44px !important;
    padding: 4px 12px !important;
    box-shadow: none !important;
    transition: border-color var(--cl-dur-fast) var(--cl-ease);
}

.cl-dropdown .wrap:hover {
    border-color: var(--cl-text-muted) !important;
}

.cl-dropdown .wrap:focus-within {
    border-color: var(--cl-accent) !important;
}

.cl-dropdown .secondary-wrap,
.cl-dropdown .wrap-inner,
.cl-dropdown input,
.cl-dropdown input:focus {
    border: none !important;
    box-shadow: none !important;
    background: transparent !important;
    outline: none !important;
}

.cl-dropdown input {
    color: var(--cl-text-primary) !important;
    font-family: var(--cl-font-sans) !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    padding: 4px !important;
}

.cl-dropdown input::placeholder {
    color: var(--cl-text-muted) !important;
    font-weight: 400 !important;
}

.cl-dropdown svg.dropdown-arrow,
.cl-dropdown .icon-wrap svg {
    color: var(--cl-text-secondary) !important;
    width: 16px !important;
    height: 16px !important;
}

.cl-dropdown ul.options,
.gradio-dropdown ul.options,
.gradio-container ul.options[role="listbox"] {
    background: var(--cl-surface) !important;
    border: 1px solid var(--cl-hairline-strong) !important;
    border-radius: var(--cl-radius-sm) !important;
    box-shadow: 0 8px 24px rgba(17, 24, 39, 0.08) !important;
    padding: 4px !important;
    margin-top: 4px !important;
    max-height: 256px !important;
    overflow-y: auto !important;
    z-index: 1200 !important;
}

.cl-dropdown ul.options li.item,
.gradio-dropdown ul.options li.item,
.gradio-container ul.options [role="option"] {
    background: transparent !important;
    color: var(--cl-text-primary) !important;
    font-family: var(--cl-font-sans) !important;
    font-size: 14px !important;
    font-weight: 400 !important;
    padding: 8px 12px !important;
    border-radius: var(--cl-radius-xs) !important;
    margin-bottom: 4px !important;
    cursor: pointer !important;
    transition: background-color var(--cl-dur-fast) var(--cl-ease), color var(--cl-dur-fast) var(--cl-ease);
}

.cl-dropdown ul.options li.item:hover,
.cl-dropdown ul.options li.item.active,
.gradio-dropdown ul.options li.item:hover,
.gradio-dropdown ul.options li.item.active,
.gradio-container ul.options [role="option"]:hover {
    background: var(--cl-surface-raised) !important;
    color: var(--cl-text-primary) !important;
}

.cl-dropdown ul.options li.item.selected,
.gradio-dropdown ul.options li.item.selected,
.gradio-container ul.options [role="option"][aria-selected="true"] {
    background: var(--cl-accent-soft) !important;
    color: var(--cl-accent) !important;
    font-weight: 500 !important;
}

.cl-sample-row .cl-btn-secondary button {
    min-height: 44px !important;
}

/* Action Footer & Buttons (Consistent 8px Radius, 4px Grid) */
.cl-action-bar {
    margin-top: 16px !important;
    padding-top: 16px !important;
    border-top: 1px solid var(--cl-hairline) !important;
    align-items: center !important;
    gap: 12px !important;
}

.gradio-container button.primary, .cl-btn-primary button {
    background: var(--cl-accent) !important;
    color: var(--cl-on-accent) !important;
    border: 1px solid var(--cl-accent) !important;
    border-radius: var(--cl-radius-sm) !important;
    min-height: 44px !important;
    padding: 8px 20px !important;
    font-family: var(--cl-font-sans) !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    line-height: 20px !important;
    box-shadow: 0 1px 2px rgba(17, 24, 39, 0.06) !important;
    transition: background-color var(--cl-dur-fast) var(--cl-ease),
                border-color var(--cl-dur-fast) var(--cl-ease),
                transform var(--cl-dur-fast) var(--cl-ease) !important;
}

.gradio-container button.primary:hover, .cl-btn-primary button:hover {
    background: var(--cl-accent-hover) !important;
    border-color: var(--cl-accent-hover) !important;
}

.gradio-container button.primary:active,
.cl-btn-primary button:active,
.gradio-container button.secondary:active,
.cl-btn-secondary button:active,
.cl-btn-tamper button:active {
    transform: scale(0.98);
}

.gradio-container button.secondary, .cl-btn-secondary button {
    background: var(--cl-surface) !important;
    color: var(--cl-text-primary) !important;
    border: 1px solid var(--cl-hairline-strong) !important;
    border-radius: var(--cl-radius-sm) !important;
    min-height: 44px !important;
    padding: 8px 16px !important;
    font-family: var(--cl-font-sans) !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    line-height: 20px !important;
    box-shadow: 0 1px 2px rgba(17, 24, 39, 0.04) !important;
    transition: background-color var(--cl-dur-fast) var(--cl-ease),
                border-color var(--cl-dur-fast) var(--cl-ease),
                transform var(--cl-dur-fast) var(--cl-ease) !important;
}

.gradio-container button.secondary:hover, .cl-btn-secondary button:hover {
    background: var(--cl-surface-raised) !important;
    border-color: var(--cl-hairline-strong) !important;
}

.cl-btn-tamper button {
    background: var(--cl-negative-bg) !important;
    color: var(--cl-negative) !important;
    border: 1px solid var(--cl-negative-border) !important;
    border-radius: var(--cl-radius-sm) !important;
    min-height: 40px !important;
    padding: 8px 16px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    transition: background-color var(--cl-dur-fast) var(--cl-ease),
                border-color var(--cl-dur-fast) var(--cl-ease),
                transform var(--cl-dur-fast) var(--cl-ease) !important;
}

.cl-btn-tamper button:hover {
    background: rgba(185, 28, 28, 0.12) !important;
    border-color: var(--cl-negative) !important;
}

/* Step-by-Step Modal Overlay & Dialog (WAI-ARIA Compatible) */
@keyframes clModalIn {
    from {
        opacity: 0;
        transform: translateY(8px);
    }
    to {
        opacity: 1;
        transform: none;
    }
}

@keyframes clStepIn {
    from {
        opacity: 0;
    }
    to {
        opacity: 1;
    }
}

#cl-wizard-modal-backdrop:not(.hide):not(.hidden) {
    position: fixed !important;
    inset: 0 !important;
    z-index: 950 !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: flex-start !important;
    padding: 24px 16px !important;
    background: rgba(17, 24, 39, 0.56) !important;
    backdrop-filter: blur(4px) !important;
    -webkit-backdrop-filter: blur(4px) !important;
    overflow-y: auto !important;
    margin: 0 !important;
    max-width: none !important;
    width: 100vw !important;
    min-height: 100vh !important;
    box-sizing: border-box !important;
}

#cl-wizard-modal-backdrop.hide,
#cl-wizard-modal-backdrop.hidden {
    display: none !important;
}

#cl-wizard-modal-dialog {
    position: relative !important;
    flex: 0 1 auto !important;
    width: 100% !important;
    max-width: 864px !important;
    margin: auto !important;
    background: var(--cl-surface) !important;
    border: 1px solid var(--cl-hairline) !important;
    border-radius: var(--cl-radius-lg) !important;
    padding: 24px !important;
    box-shadow: 0 16px 40px rgba(17, 24, 39, 0.18) !important;
    overflow: visible !important;
    animation: clModalIn var(--cl-dur-enter) var(--cl-ease) both;
}

#cl-wizard-modal-dialog:focus {
    outline: none !important;
}

.cl-modal-topbar {
    align-items: flex-start !important;
    justify-content: space-between !important;
    gap: 16px !important;
    padding-bottom: 16px !important;
    margin-bottom: 16px !important;
    border-bottom: 1px solid var(--cl-hairline) !important;
}

.cl-modal-head-copy {
    display: flex;
    flex-direction: column;
    gap: 4px;
    min-width: 0;
}

.cl-modal-title {
    font-family: var(--cl-font-sans) !important;
    font-size: 24px !important;
    font-weight: 500 !important;
    line-height: 1.2 !important;
    letter-spacing: -0.02em !important;
    color: var(--cl-text-primary) !important;
    margin: 0 !important;
}

.cl-modal-desc {
    font-size: 14px;
    line-height: 20px;
    color: var(--cl-text-secondary);
    margin: 0;
}

.cl-modal-close-btn {
    flex: 0 0 auto !important;
    min-width: auto !important;
    width: auto !important;
}

.cl-modal-close-btn button {
    min-height: 36px !important;
    min-width: 88px !important;
    padding: 8px 12px !important;
    background: var(--cl-surface) !important;
    color: var(--cl-text-primary) !important;
    border: 1px solid var(--cl-hairline-strong) !important;
    border-radius: var(--cl-radius-sm) !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    white-space: nowrap !important;
}

.cl-modal-close-btn button:hover {
    background: var(--cl-surface-raised) !important;
}

#cl-wizard-modal-dialog .cl-progress-card {
    padding: 16px;
    margin-bottom: 16px;
}

.cl-modal-step-body {
    position: relative !important;
    z-index: 5 !important;
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
    box-shadow: none !important;
    overflow: visible !important;
    animation: clStepIn var(--cl-dur-enter) var(--cl-ease);
}

/* Compact Dark Footer */
.cl-footer {
    margin-top: 24px;
    background: var(--cl-surface-dark);
    color: var(--cl-on-dark-muted) !important;
    border: 1px solid var(--cl-surface-dark-elevated);
    border-radius: var(--cl-radius-md);
    padding: 16px 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
    font-size: 12px;
    line-height: 16px;
}

.cl-footer-brand,
.cl-footer-brand span {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: var(--cl-on-dark) !important;
    font-size: 13px;
    font-weight: 500;
}

.cl-footer-brand .cl-brand-mark {
    color: #93c5fd !important;
}

.cl-footer-meta {
    font-family: var(--cl-font-mono);
    font-size: 12px;
    color: var(--cl-on-dark-muted) !important;
}

@media (max-width: 768px) {
    .cl-hero-card { padding: 16px !important; }
    .cl-hero-title { font-size: 24px !important; }
    .cl-spec-strip { padding: 8px 12px; gap: 4px; }
    .cl-ov-grid { grid-template-columns: 1fr; }
    .cl-jump-bar { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
    #cl-wizard-modal-backdrop:not(.hide):not(.hidden) { padding: 12px !important; }
    #cl-wizard-modal-dialog { padding: 16px !important; border-radius: var(--cl-radius-md) !important; }
    .cl-modal-title { font-size: 20px !important; }
    .cl-pb-sub { display: none; }
    .cl-meta-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .cl-metrics-grid, .cl-checklist, .cl-transform-grid { grid-template-columns: 1fr; }
    .cl-actor-strip { grid-template-columns: 1fr; }
    .cl-flow-conn { flex-direction: row; padding: 4px 0; }
    .cl-flow-arrow-ico { transform: rotate(90deg); }
}

@media (prefers-reduced-motion: reduce) {
    * { transition: none !important; animation: none !important; }
}
"""

MODAL_A11Y_JS = """
() => {
    if (window.__clWizardModalBound) return;
    window.__clWizardModalBound = true;

    let wasOpen = false;
    let lastTriggerEl = null;

    const FOCUSABLE_SELECTOR = [
        'a[href]',
        'button:not([disabled])',
        'input:not([disabled]):not([type="hidden"])',
        'textarea:not([disabled])',
        'select:not([disabled])',
        '[tabindex]:not([tabindex="-1"])'
    ].join(',');

    function getModalEls() {
        const backdrop = document.getElementById('cl-wizard-modal-backdrop');
        const dialog = document.getElementById('cl-wizard-modal-dialog');
        const closeWrap = document.getElementById('cl-modal-close-btn');
        const closeBtn = closeWrap ? (closeWrap.querySelector('button') || closeWrap) : null;
        return { backdrop, dialog, closeBtn };
    }

    function isVisible(el) {
        if (!el || !el.isConnected) return false;
        if (el.classList.contains('hide') || el.classList.contains('hidden')) return false;
        const style = window.getComputedStyle(el);
        return style.display !== 'none' && style.visibility !== 'hidden';
    }

    function syncModalA11y() {
        const { backdrop, dialog, closeBtn } = getModalEls();
        const nowOpen = isVisible(backdrop) && isVisible(dialog);

        if (dialog) {
            dialog.setAttribute('role', 'dialog');
            dialog.setAttribute('aria-modal', 'true');
            dialog.setAttribute('aria-labelledby', 'cl-modal-title');
            dialog.setAttribute('aria-describedby', 'cl-modal-desc');
            if (!dialog.hasAttribute('tabindex')) {
                dialog.setAttribute('tabindex', '-1');
            }
        }
        if (closeBtn) {
            closeBtn.setAttribute('aria-label', 'Đóng hộp thoại');
        }

        if (nowOpen && !wasOpen) {
            lastTriggerEl = document.activeElement;
            document.body.style.overflow = 'hidden';
            const modalEl = dialog;
            if (modalEl) {
                requestAnimationFrame(() => {
                    if (modalEl && modalEl.isConnected) {
                        modalEl.focus({ preventScroll: true });
                    }
                });
            }
        } else if (!nowOpen && wasOpen) {
            document.body.style.overflow = '';
            const returnEl = lastTriggerEl;
            lastTriggerEl = null;
            if (returnEl && returnEl.isConnected && typeof returnEl.focus === 'function') {
                requestAnimationFrame(() => {
                    if (returnEl && returnEl.isConnected) {
                        returnEl.focus({ preventScroll: true });
                    }
                });
            }
        }
        wasOpen = nowOpen;
    }

    document.addEventListener('keydown', (e) => {
        const { backdrop, dialog, closeBtn } = getModalEls();
        if (!isVisible(backdrop) || !isVisible(dialog)) return;

        if (e.key === 'Escape') {
            const openListbox = dialog.querySelector('ul.options[role="listbox"], ul.options');
            if (openListbox && isVisible(openListbox)) {
                return;
            }
            if (closeBtn) {
                e.preventDefault();
                closeBtn.click();
            }
            return;
        }

        if (e.key === 'Tab') {
            const focusables = Array.from(dialog.querySelectorAll(FOCUSABLE_SELECTOR))
                .filter((el) => isVisible(el) && el.offsetParent !== null);
            if (!focusables.length) return;
            const first = focusables[0];
            const last = focusables[focusables.length - 1];
            if (e.shiftKey) {
                if (document.activeElement === first || !dialog.contains(document.activeElement)) {
                    e.preventDefault();
                    last.focus();
                }
            } else {
                if (document.activeElement === last || !dialog.contains(document.activeElement)) {
                    e.preventDefault();
                    first.focus();
                }
            }
        }
    });

    document.addEventListener('click', (e) => {
        const { backdrop, dialog, closeBtn } = getModalEls();
        if (!isVisible(backdrop) || !isVisible(dialog)) return;
        if (e.target === backdrop && closeBtn) {
            closeBtn.click();
        }
    });

    const observer = new MutationObserver(() => syncModalA11y());
    observer.observe(document.body, {
        childList: true,
        subtree: true,
        attributes: true,
        attributeFilter: ['class', 'style']
    });
    syncModalA11y();
}
"""
