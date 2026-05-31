from django import template

register = template.Library()


def _fmt(value, decimals=2):
    try:
        v = float(value)
        return f"{v:,.{decimals}f}"
    except (ValueError, TypeError):
        return str(value)


@register.filter
def fmt_mxn(value):
    return f"${_fmt(value, 2)}"


@register.filter
def fmt_usd(value):
    return f"USD {_fmt(value, 2)}"


@register.filter
def fmt_eur(value):
    return f"€{_fmt(value, 2)}"


@register.filter
def fmt_qty(value):
    try:
        v = float(value)
        if v == int(v):
            return f"{int(v):,}"
        return f"{v:,.2f}"
    except (ValueError, TypeError):
        return str(value)
