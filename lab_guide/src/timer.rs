//! Lab countdown helpers. Times are Unix seconds in UTC, stored in
//! progress.json as ISO 8601 text.

/// Warning starts when this many seconds are left.
pub const WARNING_SECS: i64 = 10 * 60;

/// Seconds left. Negative once the time ran out.
pub fn remaining_secs(started_at: i64, now: i64, duration_minutes: u32) -> i64 {
    started_at + i64::from(duration_minutes) * 60 - now
}

pub fn is_warning(remaining: i64) -> bool {
    remaining > 0 && remaining <= WARNING_SECS
}

/// `H:MM:SS`, or `0:00:00` when the time ran out.
pub fn format_clock(remaining: i64) -> String {
    let r = remaining.max(0);
    format!("{}:{:02}:{:02}", r / 3600, (r % 3600) / 60, r % 60)
}

/// Days since 1970-01-01 for a civil date (proleptic Gregorian).
fn days_from_civil(y: i64, m: i64, d: i64) -> i64 {
    let y = if m <= 2 { y - 1 } else { y };
    let era = y.div_euclid(400);
    let yoe = y - era * 400;
    let doy = (153 * (if m > 2 { m - 3 } else { m + 9 }) + 2) / 5 + d - 1;
    let doe = yoe * 365 + yoe / 4 - yoe / 100 + doy;
    era * 146_097 + doe - 719_468
}

fn civil_from_days(z: i64) -> (i64, i64, i64) {
    let z = z + 719_468;
    let era = z.div_euclid(146_097);
    let doe = z - era * 146_097;
    let yoe = (doe - doe / 1460 + doe / 36_524 - doe / 146_096) / 365;
    let doy = doe - (365 * yoe + yoe / 4 - yoe / 100);
    let mp = (5 * doy + 2) / 153;
    let d = doy - (153 * mp + 2) / 5 + 1;
    let m = if mp < 10 { mp + 3 } else { mp - 9 };
    let y = yoe + era * 400 + i64::from(m <= 2);
    (y, m, d)
}

/// `2026-12-18T12:00:00+00:00`.
pub fn format_iso(secs: i64) -> String {
    let (y, m, d) = civil_from_days(secs.div_euclid(86_400));
    let t = secs.rem_euclid(86_400);
    format!(
        "{y:04}-{m:02}-{d:02}T{:02}:{:02}:{:02}+00:00",
        t / 3600,
        (t % 3600) / 60,
        t % 60
    )
}

/// Parses `YYYY-MM-DDTHH:MM:SS` followed by optional fraction and `Z` or
/// `+HH:MM` / `-HH:MM`.
pub fn parse_iso(text: &str) -> Option<i64> {
    let b = text.as_bytes();
    if b.len() < 19 || b[4] != b'-' || b[7] != b'-' || !matches!(b[10], b'T' | b' ') {
        return None;
    }
    let num = |a: usize, z: usize| text.get(a..z)?.parse::<i64>().ok();
    let (y, mo, d) = (num(0, 4)?, num(5, 7)?, num(8, 10)?);
    let (h, mi, s) = (num(11, 13)?, num(14, 16)?, num(17, 19)?);
    if !(1..=12).contains(&mo) || !(1..=31).contains(&d) || h > 23 || mi > 59 || s > 60 {
        return None;
    }
    let mut rest = &text[19..];
    if let Some(frac) = rest.strip_prefix('.') {
        let digits = frac.bytes().take_while(u8::is_ascii_digit).count();
        rest = &frac[digits..];
    }
    let offset = match rest {
        "" | "Z" => 0,
        _ => {
            let sign = match rest.as_bytes()[0] {
                b'+' => 1,
                b'-' => -1,
                _ => return None,
            };
            let oh = rest.get(1..3)?.parse::<i64>().ok()?;
            let om = rest.get(4..6)?.parse::<i64>().ok()?;
            sign * (oh * 3600 + om * 60)
        }
    };
    Some(days_from_civil(y, mo, d) * 86_400 + h * 3600 + mi * 60 + s - offset)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn clock_format() {
        assert_eq!(format_clock(5400), "1:30:00");
        assert_eq!(format_clock(65), "0:01:05");
        assert_eq!(format_clock(-5), "0:00:00");
    }

    #[test]
    fn warning_starts_at_ten_minutes() {
        assert!(!is_warning(601));
        assert!(is_warning(600));
        assert!(is_warning(1));
        assert!(!is_warning(0));
        assert!(!is_warning(-30));
    }

    #[test]
    fn remaining_counts_down() {
        assert_eq!(remaining_secs(1000, 1000, 90), 5400);
        assert_eq!(remaining_secs(1000, 1000 + 5400 - 600, 90), 600);
        assert!(remaining_secs(1000, 1000 + 5401, 90) < 0);
    }

    #[test]
    fn iso_round_trip() {
        let secs = parse_iso("2026-12-18T12:00:00+00:00").unwrap();
        assert_eq!(format_iso(secs), "2026-12-18T12:00:00+00:00");
        assert_eq!(parse_iso("1970-01-01T00:00:00Z"), Some(0));
        assert_eq!(parse_iso("2026-12-18T12:00:00.250Z"), Some(secs));
        assert_eq!(parse_iso("2026-12-18T14:00:00+02:00"), Some(secs));
        assert_eq!(parse_iso("not a date"), None);
    }
}
