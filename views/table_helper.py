TABLE_STYLE = """
<style>
.bb-table {
    width: 100%;
    border-collapse: collapse;
    background: rgba(255,255,255,0.04);
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.08);
}
.bb-table thead tr {
    background: rgba(255,255,255,0.07);
    border-bottom: 1px solid rgba(255,255,255,0.12);
}
.bb-table th {
    padding: 13px 16px;
    text-align: left;
    color: rgba(255,255,255,0.45);
    font-weight: 500;
    font-size: 0.82rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}
.bb-table tbody tr {
    border-bottom: 1px solid rgba(255,255,255,0.05);
    transition: background 0.2s;
}
.bb-table tbody tr:hover {
    background: rgba(239,68,68,0.07);
}
.bb-table tbody tr:last-child {
    border-bottom: none;
}
.bb-table td {
    padding: 12px 16px;
    color: rgba(255,255,255,0.88);
    font-size: 0.9rem;
}
</style>
"""

def render_table(headers, rows_data, col_styles=None):
    if col_styles is None:
        col_styles = {}

    header_html = ""
    for h in headers:
        style = col_styles.get(h, "")
        header_html += "<th style='" + style + "'>" + h + "</th>"

    rows_html = ""
    for row in rows_data:
        rows_html += "<tr>"
        for i, cell in enumerate(row):
            h = headers[i] if i < len(headers) else ""
            style = col_styles.get(h, "")
            rows_html += "<td style='" + style + "'>" + str(cell) + "</td>"
        rows_html += "</tr>"

    return (
        TABLE_STYLE +
        "<table class='bb-table'>"
        "<thead><tr>" + header_html + "</tr></thead>"
        "<tbody>" + rows_html + "</tbody>"
        "</table>"
    )