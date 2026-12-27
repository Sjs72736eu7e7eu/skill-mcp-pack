"""MCP server: Persian text and Jalali date tools."""
import datetime

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("persian-tools")


@mcp.tool()
def to_jalali(date: str) -> str:
    """Convert a Gregorian date (YYYY-MM-DD, years 1800-2200) to Jalali."""
    d = datetime.date.fromisoformat(date)
    if not 1800 <= d.year <= 2200:
        raise ValueError("year must be between 1800 and 2200")
    offsets = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = d.year + 1 if d.month > 2 else d.year
    days = (355666 + 365 * d.year + (gy2 + 3) // 4 - (gy2 + 99) // 100
            + (gy2 + 399) // 400 + d.day + offsets[d.month - 1])
    jy = -1595 + 33 * (days // 12053)
    days %= 12053
    jy += 4 * (days // 1461)
    days %= 1461
    if days > 365:
        jy += (days - 1) // 365
        days = (days - 1) % 365
    if days < 186:
        jm, jd = 1 + days // 31, 1 + days % 31
    else:
        jm, jd = 7 + (days - 186) // 30, 1 + (days - 186) % 30
    return f"{jy:04d}-{jm:02d}-{jd:02d}"


@mcp.tool()
def normalize_persian(text: str) -> str:
    """Replace Arabic yeh/kaf with Persian ones and tidy spaces."""
    text = text.translate(str.maketrans({"\u064a": "\u06cc", "\u0643": "\u06a9"}))
    return "\n".join(" ".join(line.split(" ")).strip() for line in text.split("\n"))


@mcp.tool()
def convert_digits(text: str, to: str = "fa") -> str:
    """Convert digits to Persian (to='fa') or English (to='en')."""
    en, fa, ar = "0123456789", "۰۱۲۳۴۵۶۷۸۹", "٠١٢٣٤٥٦٧٨٩"
    if to == "fa":
        return text.translate(str.maketrans(en + ar, fa + fa))
    if to == "en":
        return text.translate(str.maketrans(fa + ar, en + en))
    raise ValueError("to must be 'fa' or 'en'")


if __name__ == "__main__":
    mcp.run()
