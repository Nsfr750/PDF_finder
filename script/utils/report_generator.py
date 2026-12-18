"""Duplicate report generation with statistics and multi-format export.

Supports CSV, HTML, PDF (via PyMuPDF) and Excel (.xlsx via openpyxl).
"""
import csv
import html
import logging
import os
from datetime import datetime
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


def _files_of_group(group) -> List[str]:
    """Normalize a duplicate group into a list of file paths."""
    if isinstance(group, dict):
        group = group.get('files', [])
    files = []
    for f in group or []:
        if isinstance(f, dict):
            p = f.get('path', '')
        else:
            p = str(f)
        if p:
            files.append(os.path.normpath(p))
    return files


def _file_size(path: str) -> int:
    try:
        return os.path.getsize(path)
    except OSError:
        return 0


def collect_statistics(duplicate_groups) -> Dict[str, Any]:
    """Compute statistics over scan results.

    Args:
        duplicate_groups: List of duplicate groups (lists of paths or dicts).

    Returns:
        Dictionary with aggregate statistics.
    """
    groups = [_files_of_group(g) for g in (duplicate_groups or [])]
    groups = [g for g in groups if len(g) > 1]

    total_files = sum(len(g) for g in groups)
    redundant_files = sum(len(g) - 1 for g in groups)
    group_sizes = [len(g) for g in groups]
    wasted_bytes = 0
    size_distribution: Dict[str, int] = {
        '< 1 MB': 0, '1-10 MB': 0, '10-100 MB': 0, '> 100 MB': 0
    }

    for g in groups:
        sizes = [_file_size(f) for f in g]
        if sizes:
            wasted_bytes += (len(g) - 1) * max(sizes)
        for s in sizes:
            mb = s / (1024 * 1024)
            if mb < 1:
                size_distribution['< 1 MB'] += 1
            elif mb < 10:
                size_distribution['1-10 MB'] += 1
            elif mb < 100:
                size_distribution['10-100 MB'] += 1
            else:
                size_distribution['> 100 MB'] += 1

    return {
        'generated_at': datetime.now().isoformat(timespec='seconds'),
        'group_count': len(groups),
        'total_files': total_files,
        'redundant_files': redundant_files,
        'wasted_bytes': wasted_bytes,
        'largest_group': max(group_sizes) if group_sizes else 0,
        'avg_group_size': (sum(group_sizes) / len(group_sizes)) if group_sizes else 0.0,
        'size_distribution': size_distribution,
        'groups': groups,
    }


def export_csv(stats: Dict[str, Any], dest_path: str) -> None:
    """Export duplicate groups to CSV."""
    with open(dest_path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['Group', 'File', 'Size (bytes)', 'Modified', 'Tags'])
        try:
            from .tags import tag_store
            get_tags = tag_store.get_tags
        except Exception:
            get_tags = lambda p: []
        for gi, group in enumerate(stats['groups'], 1):
            for path in group:
                try:
                    mtime = datetime.fromtimestamp(os.path.getmtime(path)).isoformat(timespec='seconds')
                except OSError:
                    mtime = ''
                writer.writerow([gi, path, _file_size(path), mtime, "; ".join(get_tags(path))])
    logger.info(f"CSV report written to {dest_path}")


def export_html(stats: Dict[str, Any], dest_path: str) -> None:
    """Export a styled HTML report with statistics."""
    e = html.escape
    rows = []
    for gi, group in enumerate(stats['groups'], 1):
        for path in group:
            rows.append(
                f"<tr><td>{gi}</td><td>{e(path)}</td>"
                f"<td class='num'>{_file_size(path):,}</td></tr>"
            )
    doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<title>PDF Duplicate Finder - Report</title>
<style>
body {{ font-family: Segoe UI, Arial, sans-serif; margin: 2em; color: #222; }}
h1 {{ color: #b71c1c; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #ccc; padding: 6px 10px; text-align: left; }}
th {{ background: #eee; }}
td.num {{ text-align: right; }}
.summary li {{ margin: 4px 0; }}
</style></head><body>
<h1>PDF Duplicate Finder - Report</h1>
<p>Generated: {e(stats['generated_at'])}</p>
<ul class="summary">
<li><b>Duplicate groups:</b> {stats['group_count']}</li>
<li><b>Files involved:</b> {stats['total_files']}</li>
<li><b>Redundant files:</b> {stats['redundant_files']}</li>
<li><b>Estimated wasted space:</b> {stats['wasted_bytes']:,} bytes</li>
<li><b>Largest group:</b> {stats['largest_group']} files</li>
<li><b>Average group size:</b> {stats['avg_group_size']:.1f}</li>
</ul>
<h2>Size distribution</h2>
<ul>""" + "".join(
        f"<li><b>{e(k)}:</b> {v} files</li>"
        for k, v in stats['size_distribution'].items()
    ) + f"""</ul>
<h2>Duplicate files</h2>
<table><tr><th>Group</th><th>File</th><th>Size (bytes)</th></tr>
{''.join(rows)}
</table></body></html>"""
    with open(dest_path, 'w', encoding='utf-8') as f:
        f.write(doc)
    logger.info(f"HTML report written to {dest_path}")


def export_pdf(stats: Dict[str, Any], dest_path: str) -> None:
    """Export a PDF report using PyMuPDF."""
    import pymupdf

    doc = pymupdf.open()
    page = doc.new_page()
    margin, y = 50, 60
    line_h = 16

    def write(line: str, size: int = 10):
        nonlocal y, page
        if y > page.rect.height - margin:
            page = doc.new_page()
            y = margin
        page.insert_text((margin, y), line, fontsize=size)
        y += line_h

    write("PDF Duplicate Finder - Report", 16)
    write(f"Generated: {stats['generated_at']}")
    write(f"Duplicate groups: {stats['group_count']}")
    write(f"Files involved: {stats['total_files']}")
    write(f"Redundant files: {stats['redundant_files']}")
    write(f"Estimated wasted space: {stats['wasted_bytes']:,} bytes")
    write(f"Largest group: {stats['largest_group']} files")
    y += line_h
    write("Duplicate files", 13)
    for gi, group in enumerate(stats['groups'], 1):
        write(f"Group {gi} ({len(group)} files)", 11)
        for path in group:
            write(f"  {path}  ({_file_size(path):,} bytes)", 9)
    doc.save(dest_path)
    doc.close()
    logger.info(f"PDF report written to {dest_path}")


def export_excel(stats: Dict[str, Any], dest_path: str) -> None:
    """Export duplicate groups to an Excel (.xlsx) workbook.

    Requires the optional ``openpyxl`` package.
    """
    from openpyxl import Workbook

    wb = Workbook()
    ws = wb.active
    ws.title = "Summary"
    ws.append(["Metric", "Value"])
    for key in ('generated_at', 'group_count', 'total_files',
                'redundant_files', 'wasted_bytes', 'largest_group',
                'avg_group_size'):
        ws.append([key.replace('_', ' ').title(), stats[key]])
    ws2 = wb.create_sheet("Duplicates")
    ws2.append(["Group", "File", "Size (bytes)"])
    for gi, group in enumerate(stats['groups'], 1):
        for path in group:
            ws2.append([gi, path, _file_size(path)])
    wb.save(dest_path)
    logger.info(f"Excel report written to {dest_path}")


EXPORTERS = {
    '.csv': export_csv,
    '.html': export_html,
    '.pdf': export_pdf,
    '.xlsx': export_excel,
}


def export_report(duplicate_groups, dest_path: str) -> Dict[str, Any]:
    """Export scan results to a file; the format is picked from the extension.

    Args:
        duplicate_groups: Scan results to report on.
        dest_path: Destination path (.csv, .html, .pdf or .xlsx).

    Returns:
        The statistics dictionary that was exported.
    """
    stats = collect_statistics(duplicate_groups)
    ext = os.path.splitext(dest_path)[1].lower()
    exporter = EXPORTERS.get(ext)
    if exporter is None:
        raise ValueError(f"Unsupported report format: {ext}")
    exporter(stats, dest_path)
    return stats
