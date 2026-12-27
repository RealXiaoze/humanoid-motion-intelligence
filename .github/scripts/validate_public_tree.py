from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit


ROOT = Path(__file__).resolve().parents[2]
EXPORT_MANIFEST = ROOT / ".github" / "public-release.json"
EXPECTED_CONTENT_FILES = 1027
EXPECTED_OPERATIONAL_FILES = 6
EXPECTED_TOPIC_PAGES = 10
EXPECTED_PAPER_PAGES = 768
EXPECTED_PAPER_IMAGES = 201
EXPECTED_PAPER_IDS = set('P001 P002 P003 P004 P005 P006 P007 P008 P009 P010 P011 P012 P013 P014 P015 P016 P017 P018 P019 P020 P021 P022 P023 P024 P025 P026 P027 P028 P029 P030 P031 P032 P033 P034 P035 P036 P037 P038 P039 P040 P041 P042 P043 P044 P045 P046 P047 P048 P049 P050 P051 P052 P053 P054 P055 P056 P057 P058 P059 P060 P061 P062 P063 P064 P065 P066 P067 P068 P069 P070 P071 P072 P073 P074 P075 P076 P077 P078 P079 P080 P081 P082 P083 P084 P085 P086 P087 P088 P089 P090 P091 P092 P093 P094 P095 P096 P097 P098 P099 P100 P101 P102 P103 P104 P105 P106 P107 P108 P109 P110 P111 P112 P113 P114 P115 P116 P117 P118 P119 P120 P121 P122 P123 P124 P125 P126 P127 P128 P129 P130 P131 P132 P133 P134 P135 P136 P137 P138 P139 P140 P141 P142 P143 P144 P145 P146 P147 P148 P149 P150 P151 P152 P153 P154 P155 P156 P157 P158 P159 P160 P161 P162 P163 P164 P165 P166 P167 P168 P169 P170 P171 P172 P173 P174 P175 P176 P177 P178 P179 P180 P181 P182 P183 P184 P185 P186 P187 P188 P189 P190 P191 P192 P193 P194 P195 P196 P197 P198 P199 P200 P201 P202 P203 P204 P205 P206 P207 P208 P209 P210 P211 P212 P213 P214 P215 P216 P217 P218 P219 P220 P221 P222 P223 P224 P225 P226 P227 P228 P229 P230 P231 P232 P233 P234 P236 P237 P238 P239 P240 P241 P242 P243 P244 P245 P246 P247 P248 P249 P250 P251 P252 P253 P254 P255 P256 P257 P258 P259 P260 P261 P262 P263 P264 P265 P266 P267 P273 P274 P275 P276 P277 P278 P279 P285 P286 P287 P288 P289 P290 P291 P292 P293 P294 P295 P304 P305 P306 P307 P308 P309 P310 P280 P268 P269 P270 P271 P272 P281 P282 P283 P284 P296 P297 P298 P299 P311 P312 P313 P300 P301 P302 P303 P314 P315 P316 P317 P318 P319 P320 P321 P322 P323 P324 P325 P326 P327 P328 P329 P330 P331 P332 P333 P335 P336 P337 P338 P339 P340 P341 P342 P343 P344 P345 P346 P347 P348 P349 P350 P351 P352 P353 P354 P355 P356 P357 P358 P359 P360 P361 P362 P363 P364 P365 P366 P367 P368 P369 P370 P371 P372 P373 P374 P375 P376 P377 P378 P379 P380 P381 P382 P383 P384 P385 P386 P387 P388 P389 P390 P391 P392 P393 P394 P395 P396 P397 P398 P399 P400 P401 P402 P403 P404 P405 P406 P407 P408 P409 P410 P411 P412 P413 P414 P415 P416 P417 P418 P419 P420 P427 P428 P429 P430 P431 P432 P433 P434 P435 P437 P439 P421 P422 P424 P425 P426 P438 P465 P466 P467 P468 P469 P470 P440 P441 P442 P443 P444 P445 P446 P447 P448 P449 P450 P451 P452 P453 P454 P455 P456 P457 P458 P459 P460 P461 P462 P463 P464 P471 P472 P473 P474 P475 P476 P477 P478 P479 P480 P481 P482 P483 P484 P485 P486 P487 P488 P489 P490 P491 P492 P493 P494 P495 P496 P497 P498 P499 P500 P501 P502 P503 P504 P505 P506 P507 P508 P509 P510 P511 P512 P513 P514 P515 P516 P517 P518 P519 P520 P521 P522 P523 P524 P525 P526 P527 P528 P529 P530 P531 P532 P533 P534 P535 P536 P537 P538 P539 P540 P541 P542 P543 P544 P545 P546 P547 P548 P549 P550 P551 P552 P553 P554 P555 P556 P557 P558 P559 P560 P561 P562 P563 P564 P565 P566 P567 P568 P569 P570 P571 P572 P573 P574 P575 P576 P577 P578 P579 P580 P581 P582 P583 P584 P585 P586 P587 P588 P589 P590 P591 P592 P593 P594 P595 P596 P597 P598 P599 P600 P601 P602 P603 P604 P605 P606 P607 P608 P609 P610 P611 P612 P613 P614 P615 P616 P617 P618 P619 P620 P621 P622 P623 P624 P625 P626 P627 P628 P629 P630 P631 P632 P633 P634 P635 P636 P637 P638 P639 P640 P641 P642 P643 P644 P645 P646 P647 P648 P649 P650 P651 P652 P653 P654 P655 P656 P657 P658 P659 P660 P661 P662 P663 P664 P665 P666 P667 P668 P669 P670 P671 P672 P673 P674 P675 P676 P677 P678 P679 P680 P681 P682 P683 P684 P685 P686 P687 P688 P689 P690 P691 P692 P693 P694 P695 P696 P697 P698 P699 P700 P701 P702 P703 P704 P705 P706 P707 P708 P709 P710 P711 P712 P713 P714 P715 P716 P717 P718 P719 P720 P721 P722 P723 P724 P725 P726 P727 P728 P729 P730 P731 P732 P733 P734 P735 P736 P737 P738 P739 P740 P741 P742 P743 P744 P745 P746 P747 P748 P749 P750 P751 P752 P753 P754 P755 P756 P757 P758 P759 P760 P761 P762 P763 P764 P765 P766 P767 P768 P769 P770 P771 P772'.split())
EXPECTED_PROJECTS = 824
EXPECTED_DATASETS = 59
EXPECTED_TRACK_COUNTS = {
    "动作数据与重定向": (68, 68),
    "Locomotion与运动先验": (92, 85),
    "动作跟踪与全身控制": (97, 62),
    "LocoManip": (118, 63),
    "世界模型、VLA与Agent": (327, 207),
    "工程与实机部署": (66, 339),
}
PAGES_WITHOUT_EMBEDDED_FIGURES = set('P016.md P135.md P144.md P152.md P164.md P165.md P166.md P167.md P168.md P169.md P170.md P171.md P172.md P179.md P184.md P185.md P188.md P210.md P211.md P212.md P213.md P214.md P215.md P216.md P217.md P218.md P219.md P220.md P221.md P222.md P223.md P224.md P225.md P226.md P227.md P228.md P229.md P230.md P231.md P232.md P233.md P234.md P236.md P237.md P238.md P239.md P240.md P241.md P242.md P243.md P244.md P245.md P246.md P247.md P248.md P249.md P250.md P251.md P252.md P253.md P254.md P255.md P256.md P257.md P258.md P259.md P260.md P261.md P262.md P263.md P264.md P265.md P266.md P267.md P268.md P269.md P270.md P271.md P272.md P273.md P274.md P275.md P276.md P277.md P278.md P279.md P280.md P281.md P282.md P283.md P284.md P285.md P286.md P287.md P288.md P289.md P290.md P291.md P292.md P293.md P294.md P295.md P296.md P297.md P298.md P299.md P300.md P301.md P302.md P303.md P304.md P305.md P306.md P307.md P308.md P309.md P310.md P311.md P312.md P313.md P314.md P315.md P316.md P317.md P318.md P319.md P320.md P321.md P322.md P323.md P324.md P325.md P326.md P327.md P328.md P329.md P330.md P331.md P332.md P333.md P335.md P336.md P337.md P338.md P339.md P340.md P341.md P342.md P343.md P344.md P345.md P346.md P347.md P348.md P349.md P350.md P351.md P352.md P353.md P354.md P355.md P356.md P357.md P358.md P359.md P360.md P361.md P362.md P363.md P364.md P365.md P366.md P367.md P368.md P369.md P370.md P371.md P372.md P373.md P374.md P375.md P376.md P377.md P378.md P379.md P380.md P381.md P382.md P383.md P384.md P385.md P386.md P387.md P388.md P389.md P390.md P391.md P392.md P393.md P394.md P395.md P396.md P397.md P398.md P399.md P400.md P401.md P402.md P403.md P404.md P405.md P406.md P407.md P408.md P409.md P410.md P411.md P412.md P413.md P414.md P415.md P416.md P417.md P418.md P419.md P420.md P421.md P422.md P424.md P425.md P426.md P427.md P428.md P429.md P430.md P431.md P432.md P433.md P434.md P435.md P437.md P438.md P439.md P440.md P441.md P442.md P443.md P444.md P445.md P446.md P447.md P448.md P449.md P450.md P451.md P452.md P453.md P454.md P455.md P456.md P457.md P458.md P459.md P460.md P461.md P462.md P463.md P464.md P465.md P466.md P467.md P468.md P469.md P470.md P471.md P472.md P473.md P474.md P475.md P476.md P477.md P478.md P479.md P480.md P481.md P482.md P483.md P484.md P485.md P486.md P487.md P488.md P489.md P490.md P491.md P492.md P493.md P494.md P495.md P496.md P497.md P498.md P499.md P500.md P501.md P502.md P503.md P504.md P505.md P506.md P507.md P508.md P509.md P510.md P511.md P512.md P513.md P514.md P515.md P516.md P517.md P518.md P519.md P520.md P521.md P522.md P523.md P524.md P525.md P526.md P527.md P528.md P529.md P530.md P531.md P532.md P533.md P534.md P535.md P536.md P537.md P538.md P539.md P540.md P541.md P542.md P543.md P544.md P545.md P546.md P547.md P548.md P549.md P550.md P551.md P552.md P553.md P554.md P555.md P556.md P557.md P558.md P559.md P560.md P561.md P562.md P563.md P564.md P565.md P566.md P567.md P568.md P569.md P570.md P571.md P572.md P573.md P574.md P575.md P576.md P577.md P578.md P579.md P580.md P581.md P582.md P583.md P584.md P585.md P586.md P587.md P588.md P589.md P590.md P591.md P592.md P593.md P594.md P595.md P596.md P597.md P598.md P599.md P600.md P601.md P602.md P603.md P604.md P605.md P606.md P607.md P608.md P609.md P610.md P611.md P612.md P613.md P614.md P615.md P616.md P617.md P618.md P619.md P620.md P621.md P622.md P623.md P624.md P625.md P626.md P627.md P628.md P629.md P630.md P631.md P632.md P633.md P634.md P635.md P636.md P637.md P638.md P639.md P640.md P641.md P642.md P643.md P644.md P645.md P646.md P647.md P648.md P649.md P650.md P651.md P652.md P653.md P654.md P655.md P656.md P657.md P658.md P659.md P660.md P661.md P662.md P663.md P664.md P665.md P666.md P667.md P668.md P669.md P670.md P671.md P672.md P673.md P674.md P675.md P676.md P677.md P678.md P679.md P680.md P681.md P682.md P683.md P684.md P685.md P686.md P687.md P688.md P689.md P690.md P691.md P692.md P693.md P694.md P695.md P696.md P697.md P698.md P699.md P700.md P701.md P702.md P703.md P704.md P705.md P706.md P707.md P708.md P709.md P710.md P711.md P712.md P713.md P714.md P715.md P716.md P717.md P718.md P719.md P720.md P721.md P722.md P723.md P724.md P725.md P726.md P727.md P728.md P729.md P730.md P731.md P732.md P733.md P734.md P735.md P736.md P737.md P738.md P739.md P740.md P741.md P742.md P743.md P744.md P745.md P746.md P747.md P748.md P749.md P750.md P751.md P752.md P753.md P754.md P755.md P756.md P757.md P758.md P759.md P760.md P761.md P762.md P763.md P764.md P765.md P766.md P767.md P768.md P769.md P770.md P771.md P772.md'.split())
RUNTIME_IGNORED_DIRS = {".git", "__pycache__"}
RUNTIME_IGNORED_SUFFIXES = {".pyc"}
ALLOWED_TOP_LEVEL = {
    ".gitattributes",
    ".github",
    ".gitignore",
    "AGENTS.md",
    "README.md",
    "全部资料目录.md",
    "LICENSE.md",
    "具身智能公司的开源项目.md",
    "强化学习开发者必备开源资料",
    "公司与产品主表.md",
    "数据集",
    "技术与研究",
    "求职与岗位",
}
ALLOWED_GITHUB_FILES = {
    Path(".github/public-release.json"),
    Path(".github/scripts/validate_public_tree.py"),
    Path(".github/workflows/public-release-check.yml"),
    Path(".github/ISSUE_TEMPLATE/论文或技术报告候选.yml"),
    Path(".github/ISSUE_TEMPLATE/开源项目候选或复现结果.yml"),
    Path(".github/ISSUE_TEMPLATE/事实分类与技术解释纠错.yml"),
    Path(".github/ISSUE_TEMPLATE/链接失效或招聘状态变化.yml"),
}
FORBIDDEN_PARTS = {
    "99_维护与协作",
    "__MACOSX",
    "backups",
    "output",
    "tmp",
}
FORBIDDEN_SUFFIXES = {
    ".7z",
    ".bak",
    ".csv",
    ".dmg",
    ".gz",
    ".ppt",
    ".pptx",
    ".rar",
    ".tar",
    ".tgz",
    ".tmp",
    ".tsv",
    ".xls",
    ".xlsx",
    ".zip",
}
LINK_RE = re.compile(r"(!?\[[^\]]*\]\()([^)]+)(\))")
SKIP_LINK_PREFIXES = ("http://", "https://", "mailto:", "data:")
IMAGE_SUFFIXES = {".gif", ".jpeg", ".jpg", ".png", ".webp"}
READER_INTERNAL_RE = re.compile(
    r"私有源库|白名单导出|维护者|用户提供|内部备注|交叉核验|"
    r"维护数据|维护层|编辑备注|本轮覆盖快照|更新节奏|\.csv` 生成"
)
PUBLIC_MAINTENANCE_FIELD_RE = re.compile(
    r"^last_verified:\s*|最后更新时间|最后更新：|最近核验：|核验日期|"
    r"时间为(?:最后|最近一次)核验日期",
    flags=re.MULTILINE,
)
PROJECT_STATUS_FIELD_RE = re.compile(
    r"^#{1,6}[^\n]*(?:当前开放边界|开源状态|开放情况|开放范围|发布状态)|"
    r"\|\s*(?:开源|开放状态|代码状态|权重状态|许可记录|核验)\s*\||"
    r"\*\*(?:已公开内容|开放情况|关键限制|许可记录)\*\*|"
    r"(?:代码|权重)(?:仍|尚)?(?:未|待)(?:发布|开放|开源)|"
    r"(?:代码|权重)(?:已发布|已开放)",
    flags=re.MULTILINE,
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def collect_files(errors: list[str]) -> list[Path]:
    files: list[Path] = []
    for current, directories, names in os.walk(ROOT, followlinks=False):
        current_path = Path(current)
        for name in list(directories):
            candidate = current_path / name
            relative = candidate.relative_to(ROOT)
            if name in RUNTIME_IGNORED_DIRS:
                directories.remove(name)
            elif candidate.is_symlink():
                errors.append(f"公开仓库禁止符号链接目录：{relative}")
                directories.remove(name)
        for name in names:
            candidate = current_path / name
            relative = candidate.relative_to(ROOT)
            if candidate.suffix.lower() in RUNTIME_IGNORED_SUFFIXES:
                continue
            if candidate.is_symlink():
                errors.append(f"公开仓库禁止符号链接文件：{relative}")
                continue
            files.append(candidate)
    return sorted(files)


def clean_target(raw: str) -> str:
    value = raw.strip()
    if value.startswith("<") and ">" in value:
        value = value[1:value.index(">")]
    elif " " in value:
        value = value.split(" ", 1)[0]
    return unquote(value.split("#", 1)[0])


def check_paths(files: list[Path], errors: list[str]) -> None:
    top_level = {
        child.name for child in ROOT.iterdir()
        if child.name not in RUNTIME_IGNORED_DIRS
    }
    if top_level != ALLOWED_TOP_LEVEL:
        errors.append(
            "公开顶层白名单不一致；"
            f"缺少={sorted(ALLOWED_TOP_LEVEL - top_level)}；"
            f"多余={sorted(top_level - ALLOWED_TOP_LEVEL)}"
        )
    github_files = {
        path.relative_to(ROOT) for path in files
        if path.relative_to(ROOT).parts[0] == ".github"
    }
    if github_files != ALLOWED_GITHUB_FILES:
        errors.append(
            "GitHub运行文件白名单不一致；"
            f"缺少={sorted(ALLOWED_GITHUB_FILES - github_files)}；"
            f"多余={sorted(github_files - ALLOWED_GITHUB_FILES)}"
        )
    for path in files:
        relative = path.relative_to(ROOT)
        if any(part in FORBIDDEN_PARTS or part.startswith("._") for part in relative.parts):
            errors.append(f"公开仓库含维护层或系统路径：{relative}")
        if path.name in {".DS_Store", "Thumbs.db"}:
            errors.append(f"公开仓库含系统文件：{relative}")
        if path.suffix.lower() in FORBIDDEN_SUFFIXES:
            errors.append(f"公开仓库含源文档、数据表或压缩包：{relative}")


def check_export_manifest(files: list[Path], errors: list[str]) -> None:
    if not EXPORT_MANIFEST.is_file():
        errors.append("缺少.github/public-release.json")
        return
    try:
        payload = json.loads(EXPORT_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f".github/public-release.json无法读取：{exc}")
        return
    if payload.get("schema_version") != 1:
        errors.append(".github/public-release.json schema_version必须为1")
    records = payload.get("files")
    if not isinstance(records, list):
        errors.append(".github/public-release.json files必须为列表")
        return
    by_path: dict[Path, dict[str, object]] = {}
    for record in records:
        if not isinstance(record, dict) or not isinstance(record.get("path"), str):
            errors.append(".github/public-release.json含非法记录")
            continue
        relative = Path(record["path"])
        if relative.is_absolute() or ".." in relative.parts:
            errors.append(f".github/public-release.json含非法路径：{relative}")
            continue
        if relative in by_path:
            errors.append(f".github/public-release.json含重复路径：{relative}")
        by_path[relative] = record

    actual = {
        path.relative_to(ROOT) for path in files
        if path != EXPORT_MANIFEST
    }
    if set(by_path) != actual:
        errors.append(
            "公开仓库与导出清单不一致；"
            f"未登记={sorted(actual - set(by_path))}；"
            f"缺失={sorted(set(by_path) - actual)}"
        )
    for relative, record in by_path.items():
        path = ROOT / relative
        if not path.is_file():
            continue
        if record.get("size") != path.stat().st_size:
            errors.append(f"文件大小偏离导出结果：{relative}")
        if record.get("sha256") != sha256(path):
            errors.append(f"文件内容偏离导出结果：{relative}")

    content_count = sum(path.parts[0] != ".github" for path in actual)
    operational_count = len(actual) - content_count
    if content_count != EXPECTED_CONTENT_FILES:
        errors.append(
            f"公开读者内容应为{EXPECTED_CONTENT_FILES}个文件，实际为{content_count}"
        )
    if operational_count != EXPECTED_OPERATIONAL_FILES:
        errors.append(
            f"公开运行文件应为{EXPECTED_OPERATIONAL_FILES}个，实际为{operational_count}"
        )
    if payload.get("content_file_count") != content_count:
        errors.append("导出清单content_file_count与实际不一致")
    if payload.get("operational_file_count") != operational_count:
        errors.append("导出清单operational_file_count与实际不一致")


def heading_id(value: str) -> str:
    value = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    return re.sub(r"[^\w\- ]", "", re.sub(r"<[^>]+>", "", value).lower()).replace(" ", "-")


def markdown_anchors(text: str) -> set[str]:
    anchors = set(re.findall(r'<a\b[^>]*\b(?:id|name)=["\x27]([^"\x27]+)', text))
    for title in re.findall(r"^#{1,6} (.+)$", text, re.MULTILINE):
        base = heading_id(title)
        candidate, n = base, 0
        while candidate in anchors:
            n += 1
            candidate = f"{base}-{n}"
        anchors.add(candidate)
    return anchors


def paper_sections(text: str) -> dict[str, set[str]]:
    sections = {}
    # A route's explicit anchor immediately precedes its level-two heading.
    headings = list(re.finditer(r'^(?:<a id="(route-[^"]+)"></a>\s*)?## (.+)$', text, re.M))
    for i, heading in enumerate(headings):
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        ids = set(re.findall(r"/(P\d{3}\.md)\)", text[heading.end():end]))
        sections[heading[1] or heading_id(heading[2])] = ids
    return sections


def check_markdown(files: list[Path], errors: list[str]) -> None:
    root_resolved = ROOT.resolve()
    referenced_images: set[Path] = set()
    markdown_files = [path for path in files if path.suffix.lower() == ".md"]
    pages = {page: page.read_text(encoding="utf-8") for page in markdown_files}
    anchors = {page: markdown_anchors(text) for page, text in pages.items()}
    sections = {page: paper_sections(text) for page, text in pages.items()
                if page.name.startswith(("研究方向_", "06_工程与实机部署"))}
    links = {page: set() for page in pages}
    paper_returns = set()
    for page, text in pages.items():
        for number, line in enumerate(text.splitlines(), 1):
            if re.search(r'而是|而非|而不是', line):
                errors.append(f'{page.relative_to(ROOT)}:{number}: 请直接说明技术流程与用途，保留事实区别')
        relative = page.relative_to(ROOT)
        if relative.parts[0] in {"技术与研究", "技术与研究", "数据集", "强化学习开发者必备开源资料", "具身智能公司的开源项目.md", "公司与产品主表.md"} and "许可" not in relative.parts:
            for match in PROJECT_STATUS_FIELD_RE.finditer(text):
                line_no = text.count("\n", 0, match.start()) + 1
                errors.append(f"{relative}:{line_no} 项目页面应展示用途与链接，不展示开放状态字段：{match.group(0)}")
        for match in PUBLIC_MAINTENANCE_FIELD_RE.finditer(text):
            line_no = text.count("\n", 0, match.start()) + 1
            errors.append(
                f"{page.relative_to(ROOT)}:{line_no} 含公开层维护时间字段：{match.group(0)}"
            )
        for match in READER_INTERNAL_RE.finditer(text):
            line_no = text.count("\n", 0, match.start()) + 1
            errors.append(
                f"{page.relative_to(ROOT)}:{line_no} 含内部维护口吻：{match.group(0)}"
            )
        for line_no, line in enumerate(text.splitlines(), 1):
            targets = [(m[2], "![" in m[1]) for m in LINK_RE.finditer(line)]
            targets.extend((url, False) for url in re.findall(r'<a\b[^>]*\bhref=["\x27]([^"\x27]+)', line))
            for raw, image in targets:
                if raw.startswith(SKIP_LINK_PREFIXES):
                    continue
                target = clean_target(raw)
                fragment = unquote(raw.partition("#")[2])
                resolved = (page.parent / target).resolve() if target else page
                try:
                    relative = resolved.relative_to(root_resolved)
                except ValueError:
                    errors.append(
                        f"{page.relative_to(ROOT)}:{line_no} 链接越出公开仓库：{raw}"
                    )
                    continue
                if not resolved.exists():
                    errors.append(
                        f"{page.relative_to(ROOT)}:{line_no} 链接不存在：{raw}"
                    )
                elif image and resolved.is_file():
                    referenced_images.add(relative)
                elif resolved in pages:
                    links[page].add(resolved)
                    if fragment and fragment not in anchors[resolved]:
                        errors.append(f"{page.relative_to(ROOT)}:{line_no} 章节不存在：{raw}")
                    if resolved in sections and fragment and page.name in sections[resolved].get(fragment, set()):
                        paper_returns.add(page)

    direct = links.get(ROOT / "README.md", set())
    within_two = direct.union(*(links[page] for page in direct))
    arxiv_ids = {}

    paper_dir = ROOT / "技术与研究" / "论文逐篇解读"
    paper_pages = sorted(paper_dir.glob("P[0-9][0-9][0-9].md"))
    expected_names = {f"{identifier}.md" for identifier in EXPECTED_PAPER_IDS}
    if len(expected_names) != EXPECTED_PAPER_PAGES:
        errors.append("论文编号清单与预期篇数不一致")
    actual_names = {path.name for path in paper_pages}
    if actual_names != expected_names:
        errors.append(
            "论文页面集合不完整；"
            f"缺少={sorted(expected_names - actual_names)}；"
            f"多余={sorted(actual_names - expected_names)}"
        )
    index_path = paper_dir / "README.md"
    if not index_path.is_file():
        errors.append("缺少论文与技术报告解读索引")
    else:
        index_text = index_path.read_text(encoding="utf-8")
        index_names = re.findall(r"\]\((P[0-9]{3}\.md)\)", index_text)
        indexed_names = set(index_names)
        if indexed_names != expected_names or len(index_names) != len(expected_names):
            errors.append(
                "论文与技术报告解读索引必须覆盖每篇且不重复；"
                f"缺少={sorted(expected_names - indexed_names)}；"
                f"多余={sorted(indexed_names - expected_names)}；"
                f"链接数量={len(index_names)}"
            )
    for page in paper_pages:
        text = page.read_text(encoding="utf-8")
        title = re.search(r"^# [^\n]+\n", text, flags=re.MULTILINE)
        resource_line = text[title.end():].lstrip().splitlines()[0] if title else ""
        if not re.match(r"\[(?:论文|技术报告|公司研究入口|官方发布原文)(?:（v\d+）)?\]\(https?://", resource_line):
            errors.append(f"论文与项目链接应置于标题下：{page.relative_to(ROOT)}")
        if page not in within_two:
            errors.append(f"{page.name} 从首页两次点击内不可达")
        if page not in paper_returns:
            errors.append(f"{page.name} 缺少指向收录本篇的具体路线或工程小节的回链")
        arxiv = re.match(r"^\[[^\]]+\]\(https?://arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})", resource_line)
        if arxiv:
            first = arxiv_ids.setdefault(arxiv[1], page.name)
            if first != page.name:
                errors.append(f"arXiv {arxiv[1]} 重复收录：{first} 和 {page.name}")
        if not text.startswith("---\n"):
            errors.append(f"论文页面缺少front matter：{page.relative_to(ROOT)}")
        for field in ("title", "track"):
            if not re.search(rf"^{field}:\s*\S", text, flags=re.MULTILINE):
                errors.append(f"论文页面缺少{field}：{page.relative_to(ROOT)}")
        if page.name not in PAGES_WITHOUT_EMBEDDED_FIGURES and "![" not in text:
            errors.append(f"论文页面缺少论文图片：{page.relative_to(ROOT)}")

    paper_images = {
        path.relative_to(ROOT) for path in files
        if path.suffix.lower() in IMAGE_SUFFIXES
        and (ROOT / "技术与研究" / "论文逐篇解读" / "论文原图") in path.parents
    }
    if len(paper_images) != EXPECTED_PAPER_IMAGES:
        errors.append(
            f"论文图片应为{EXPECTED_PAPER_IMAGES}张，实际为{len(paper_images)}张"
        )
    orphaned = sorted(paper_images - referenced_images)
    if orphaned:
        errors.append(f"存在未被论文页面引用的图片：{orphaned}")


def check_readme_counts(errors: list[str]) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    directions = {
        "动作数据与跨本体迁移": 6,
        "运动控制与全身行为": 6,
        "物体交互与全身操作": 6,
        "世界模型与通用动作策略": 5,
        "任务规划与长程自主执行": 4,
    }
    for number, (title, route_count) in enumerate(directions.items(), 1):
        heading = f'### {number}. [{title}](技术与研究/研究方向_{title}.md)'
        if readme.count(heading) != 1:
            errors.append(f"README缺少直接展示的研究方向：{title}")
            continue
        section = readme.split(heading, 1)[1].split('\n### ', 1)[0].split('<!-- home-tracks:end -->', 1)[0]
        rows = [line for line in section.splitlines() if re.match(r'^\| \[\d+\.(?: |&nbsp;)', line)]
        if len(rows) != route_count:
            errors.append(f"README展开技术路线数量不符：{title}")
        for row in rows:
            if not 3 <= row.split('|')[-2].count('](') <= 5:
                errors.append(f"首页代表项目应精选3至5项：{title} / {row.split('|')[1]}")
        if '| 技术路线 | 展开后的核心思路 | 代表项目 |' not in section:
            errors.append(f"README技术路线表格格式不符：{title}")
        chapter = ROOT / "技术与研究" / f"研究方向_{title}.md"
        content = chapter.read_text(encoding="utf-8") if chapter.is_file() else ""
        if len(re.findall(r'<a id="route-[^\"]+"></a>', content)) != route_count:
            errors.append(f"研究方向技术路线缺失：{title}")
        if '| 技术路线 | 展开后的核心思路 | 代表项目 |' not in content:
            errors.append(f"研究方向表格格式不符：{title}")
    legacy_paths = [
        "01_动作数据与重定向.md", "02_Locomotion与运动先验.md", "03_动作跟踪与全身控制.md",
        "04_LocoManip.md", "05_世界模型VLA与Agent.md", "06_工程与实机部署.md",
    ]
    for (title, (papers, projects)), path in zip(EXPECTED_TRACK_COUNTS.items(), legacy_paths):
        chapter = ROOT / "技术与研究" / path
        expected = f"当前收录 **{papers}** 篇论文／技术报告、**{projects}** 个项目。"
        if path.startswith("02_"):
            expected = f"当前收录 **{papers}** 篇论文／技术报告、**{projects - 1}** 个项目、**1** 门课程。"
        if not chapter.is_file() or expected not in chapter.read_text(encoding="utf-8"):
            errors.append(f"章节数量与公开数据不一致：{title}；expected={expected}")
    if re.findall(r'^## (.+)$', readme, re.MULTILINE) != [
        '资料导航', '技术专题', '研究方向与技术路线', '学习与实践路径', '结合 Agent 使用', '交流与许可',
    ]:
        errors.append('README主栏目缺失或顺序不符')
    topics = {p.name for p in (ROOT / '技术与研究').glob('专题_*.md')}
    section = readme.partition('\n## 技术专题\n')[2].partition('\n## ')[0]
    listed = re.findall(r'\]\(技术与研究/(专题_[^)/]+\.md)\)', section)
    if len(topics) != EXPECTED_TOPIC_PAGES or len(listed) != len(topics) or set(listed) != topics:
        errors.append('首页技术专题与独立专题页应一一对应')
    for name in sorted(topics):
        body = (ROOT / '技术与研究' / name).read_text(encoding='utf-8')
        if '| 技术路线 | 展开后的核心思路 | 代表项目 |' not in body:
            errors.append(f'专题技术路线表格缺失：{name}')
        for pid in set(re.findall(r'\]\(论文逐篇解读/(P\d+)\.md', body)):
            paper = ROOT / '技术与研究' / '论文逐篇解读' / (pid + '.md')
            if not paper.is_file() or f'](../{name})' not in paper.read_text(encoding='utf-8'):
                errors.append(f'专题缺少论文反向链接：{name} / {pid}')
    if '<details' in readme or '<summary' in readme:
        errors.append('README不应包含折叠展示')
    directory_path = ROOT / '全部资料目录.md'
    directory_text = directory_path.read_text(encoding='utf-8') if directory_path.is_file() else ''
    directory = re.search(r'<!-- home-files:start -->(.*?)<!-- home-files:end -->', directory_text, re.DOTALL)
    if not directory:
        errors.append("独立资料目录缺少完整文件导航")
    else:
        targets = {unquote(target.split('#', 1)[0]) for target in re.findall(r'\]\(([^)]+)\)', directory.group(1))}
        expected_files = {item['path'] for item in json.loads(EXPORT_MANIFEST.read_text())['files']
                          if not item['path'].startswith('.github/')}
        if targets != expected_files:
            errors.append(f"独立文件导航覆盖不一致：missing={sorted(expected_files - targets)} extra={sorted(targets - expected_files)}")


def check_readme_badges(readme: str, errors: list[str]) -> None:
    class Images(HTMLParser):
        def __init__(self):
            super().__init__()
            self.sources: list[str] = []

        def handle_starttag(self, tag, attrs):
            if tag == 'img':
                source = dict(attrs).get('src')
                if source:
                    self.sources.append(source)

    images = Images()
    images.feed(readme)
    named_colors = {
        'brightgreen', 'green', 'yellow', 'yellowgreen', 'orange', 'red',
        'blue', 'grey', 'lightgrey', 'blueviolet',
    }
    for source in images.sources:
        url = urlsplit(source)
        if url.hostname != 'komarev.com' or url.path != '/ghpvc/':
            continue
        params = parse_qs(url.query, keep_blank_values=True)
        colors = params.get('color', ['blue'])
        if len(colors) != 1 or not (
            colors[0] in named_colors or re.fullmatch(r'[0-9a-fA-F]{6}', colors[0])
        ):
            errors.append('README访问量徽章颜色无效：应使用受支持的颜色名或六位HEX颜色')
        if not params.get('username', [''])[0].strip():
            errors.append('README访问量徽章缺少统计标识username')


def main() -> None:
    errors: list[str] = []
    files = collect_files(errors)
    check_paths(files, errors)
    check_export_manifest(files, errors)
    check_markdown(files, errors)
    check_readme_counts(errors)
    check_readme_badges((ROOT / 'README.md').read_text(encoding='utf-8'), errors)
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        raise SystemExit(1)
    print(
        "Public repository validation passed: "
        f"content={EXPECTED_CONTENT_FILES}, operational={EXPECTED_OPERATIONAL_FILES}, "
        f"papers={EXPECTED_PAPER_PAGES}, paper_images={EXPECTED_PAPER_IMAGES}, "
        "hash manifest, anchors, reciprocal routes and paper IDs verified."
    )


if __name__ == "__main__":
    main()
