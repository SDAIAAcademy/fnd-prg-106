"""Format a summary as the text the growing manager reads."""


def show(value, unit=""):
    if value is None:
        return "no data"
    if isinstance(value, float):
        return f"{value:.2f}{unit}"
    return f"{value}{unit}"


def format_report(summary, notes):
    lines = [
        f"House {summary['house']}  {summary['day']}  ({summary['readings']} readings)",
        f"  mean temperature   {show(summary['mean_temp_c'], ' C')}",
        f"  max temperature    {show(summary['max_temp_c'], ' C')}",
        f"  min humidity       {show(summary['min_rh_pct'], ' %')}",
        f"  dry hours          {show(summary['dry_hours'], ' h')}",
        f"  irrigation water   {show(summary['water_litres'], ' L')}",
        f"  notes              {len(notes)}",
    ]
    lines += [f"    - {n}" for n in notes]
    return "\n".join(lines)
