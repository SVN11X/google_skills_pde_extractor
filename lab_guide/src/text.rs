//! Lab variable substitution and the small markdown subset of the guides:
//! `code`, **bold** and [text](url).

use std::collections::{BTreeMap, HashSet};

/// What a `{{key}}` becomes when shown or copied.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Resolved {
    Value(String),
    Missing,
    /// A secret is never substituted. The owner copies it from the lab panel.
    Secret,
}

/// A piece of text, either plain or a variable reference.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Segment {
    Plain(String),
    Var { key: String, resolved: Resolved },
}

/// Values the owner typed and the keys that must never be filled.
pub struct Vars<'a> {
    pub values: &'a BTreeMap<String, String>,
    pub secrets: &'a HashSet<String>,
}

impl Vars<'_> {
    fn resolve(&self, key: &str) -> Resolved {
        if self.secrets.contains(key) {
            return Resolved::Secret;
        }
        match self.values.get(key) {
            Some(v) if !v.trim().is_empty() => Resolved::Value(v.trim().to_string()),
            _ => Resolved::Missing,
        }
    }
}

/// Splits `text` at every `{{key}}`.
pub fn segments(text: &str, vars: &Vars) -> Vec<Segment> {
    let mut out = Vec::new();
    let mut rest = text;
    while let Some(start) = rest.find("{{") {
        let Some(len) = rest[start + 2..].find("}}") else {
            break;
        };
        let key = rest[start + 2..start + 2 + len].trim();
        if key.is_empty() || key.contains('\n') {
            out.push(Segment::Plain(rest[..start + 2].to_string()));
            rest = &rest[start + 2..];
            continue;
        }
        if start > 0 {
            out.push(Segment::Plain(rest[..start].to_string()));
        }
        out.push(Segment::Var {
            key: key.to_string(),
            resolved: vars.resolve(key),
        });
        rest = &rest[start + 2 + len + 2..];
    }
    if !rest.is_empty() {
        out.push(Segment::Plain(rest.to_string()));
    }
    out
}

/// Text to copy. Missing and secret variables stay as `{{key}}`.
pub fn substitute(text: &str, vars: &Vars) -> String {
    segments(text, vars)
        .into_iter()
        .map(|s| match s {
            Segment::Plain(t) => t,
            Segment::Var {
                resolved: Resolved::Value(v),
                ..
            } => v,
            Segment::Var { key, .. } => format!("{{{{{key}}}}}"),
        })
        .collect()
}

/// Keys in `text` that are missing, in order and without repeats.
pub fn missing_keys(text: &str, vars: &Vars) -> Vec<String> {
    let mut keys: Vec<String> = Vec::new();
    for s in segments(text, vars) {
        if let Segment::Var {
            key,
            resolved: Resolved::Missing,
        } = s
            && !keys.contains(&key)
        {
            keys.push(key);
        }
    }
    keys
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Style {
    Plain,
    Code,
    Bold,
    Link(String),
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Inline {
    pub style: Style,
    pub text: String,
}

/// Parses the markdown subset. Anything else stays as plain text.
pub fn parse_inline(text: &str) -> Vec<Inline> {
    let mut out = Vec::new();
    let mut plain = String::new();
    let mut rest = text;
    let flush = |plain: &mut String, out: &mut Vec<Inline>| {
        if !plain.is_empty() {
            out.push(Inline {
                style: Style::Plain,
                text: std::mem::take(plain),
            });
        }
    };
    while let Some(c) = rest.chars().next() {
        if c == '`'
            && let Some(end) = rest[1..].find('`')
        {
            flush(&mut plain, &mut out);
            out.push(Inline {
                style: Style::Code,
                text: rest[1..1 + end].to_string(),
            });
            rest = &rest[end + 2..];
            continue;
        }
        if let Some(after) = rest.strip_prefix("**")
            && let Some(end) = after.find("**")
            && end > 0
        {
            flush(&mut plain, &mut out);
            out.push(Inline {
                style: Style::Bold,
                text: after[..end].to_string(),
            });
            rest = &after[end + 2..];
            continue;
        }
        if c == '['
            && let Some(close) = rest.find("](")
            && let Some(end) = rest[close + 2..].find(')')
            && !rest[1..close].contains('\n')
        {
            flush(&mut plain, &mut out);
            out.push(Inline {
                style: Style::Link(rest[close + 2..close + 2 + end].to_string()),
                text: rest[1..close].to_string(),
            });
            rest = &rest[close + 2 + end + 1..];
            continue;
        }
        plain.push(c);
        rest = &rest[c.len_utf8()..];
    }
    flush(&mut plain, &mut out);
    out
}

/// True for web addresses the app may hand to the default browser.
pub fn is_web_url(url: &str) -> bool {
    url.starts_with("https://") || url.starts_with("http://")
}

#[cfg(test)]
mod tests {
    use super::*;

    fn vars_with<'a>(
        values: &'a BTreeMap<String, String>,
        secrets: &'a HashSet<String>,
    ) -> Vars<'a> {
        Vars { values, secrets }
    }

    #[test]
    fn substitutes_filled_and_keeps_missing() {
        let mut values = BTreeMap::new();
        values.insert(
            "project_0.default_region".to_string(),
            " us-east1 ".to_string(),
        );
        let secrets = HashSet::new();
        let v = vars_with(&values, &secrets);
        let text = "gcloud config set compute/region {{project_0.default_region}} --project {{project_0.project_id}}";
        assert_eq!(
            substitute(text, &v),
            "gcloud config set compute/region us-east1 --project {{project_0.project_id}}"
        );
        assert_eq!(missing_keys(text, &v), vec!["project_0.project_id"]);
    }

    #[test]
    fn empty_value_counts_as_missing() {
        let mut values = BTreeMap::new();
        values.insert("a".to_string(), "  ".to_string());
        let secrets = HashSet::new();
        let v = vars_with(&values, &secrets);
        assert_eq!(missing_keys("{{a}} {{a}}", &v), vec!["a"]);
    }

    #[test]
    fn secret_is_never_substituted() {
        let mut values = BTreeMap::new();
        values.insert("user_0.password".to_string(), "hunter2".to_string());
        let secrets: HashSet<String> = ["user_0.password".to_string()].into();
        let v = vars_with(&values, &secrets);
        let out = substitute("login with {{user_0.password}}", &v);
        assert_eq!(out, "login with {{user_0.password}}");
        assert!(!out.contains("hunter2"));
        assert!(missing_keys("{{user_0.password}}", &v).is_empty());
    }

    #[test]
    fn stray_braces_stay_plain() {
        let values = BTreeMap::new();
        let secrets = HashSet::new();
        let v = vars_with(&values, &secrets);
        assert_eq!(substitute("a {{ b", &v), "a {{ b");
        assert_eq!(substitute("{{}} x", &v), "{{}} x");
    }

    #[test]
    fn markdown_subset() {
        let got = parse_inline("Open **Menu**, run `ls` and see [docs](https://example.com/x).");
        let styles: Vec<_> = got.iter().map(|i| i.style.clone()).collect();
        assert_eq!(
            styles,
            vec![
                Style::Plain,
                Style::Bold,
                Style::Plain,
                Style::Code,
                Style::Plain,
                Style::Link("https://example.com/x".to_string()),
                Style::Plain,
            ]
        );
        assert_eq!(got[1].text, "Menu");
        assert_eq!(got[3].text, "ls");
    }

    #[test]
    fn unclosed_markers_stay_plain() {
        let got = parse_inline("a `b and **c and [d");
        assert_eq!(got.len(), 1);
        assert_eq!(got[0].text, "a `b and **c and [d");
    }

    #[test]
    fn only_web_urls_open() {
        assert!(is_web_url("https://www.skills.google/x"));
        assert!(!is_web_url("file:///C:/Windows"));
        assert!(!is_web_url("javascript:alert(1)"));
    }
}
