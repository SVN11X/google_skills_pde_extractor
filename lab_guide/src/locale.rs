//! Spanish UI strings from locales/es.json.

use std::collections::HashMap;

const ES: &str = include_str!("../locales/es.json");

pub struct Locale {
    strings: HashMap<String, String>,
}

impl Locale {
    pub fn load() -> Locale {
        let strings =
            serde_json::from_str(ES).expect("locales/es.json is valid and checked by tests");
        Locale { strings }
    }

    /// The string for `key`. An unknown key shows as the key itself.
    pub fn t<'a>(&'a self, key: &'a str) -> &'a str {
        self.strings.get(key).map_or(key, String::as_str)
    }

    /// Like `t`, replacing `{0}`, `{1}`... with `args`.
    pub fn tf(&self, key: &str, args: &[&str]) -> String {
        let mut out = self.t(key).to_string();
        for (i, a) in args.iter().enumerate() {
            out = out.replace(&format!("{{{i}}}"), a);
        }
        out
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn locale_parses_and_formats() {
        let l = Locale::load();
        assert_ne!(l.t("app_title"), "app_title");
        assert_eq!(l.t("no_such_key"), "no_such_key");
        assert!(l.tf("time_left", &["0:09:59"]).contains("0:09:59"));
    }

    #[test]
    fn every_key_used_in_the_app_exists() {
        let l = Locale::load();
        let src = include_str!("app.rs");
        let mut checked = 0;
        for call in [".t(\"", ".tf(\""] {
            for part in src.split(call).skip(1) {
                let key = part.split('"').next().unwrap();
                assert!(l.strings.contains_key(key), "missing locale key {key}");
                checked += 1;
            }
        }
        assert!(checked > 20);
    }
}
