//! Reading and writing progress.json. Writes are atomic: the file is written
//! next to the target and renamed over it.

use crate::model::{Guide, LabProgress, Progress};
use std::fs;
use std::io::Write;
use std::path::Path;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum LocalState {
    NotStarted,
    InProgress,
    Finished,
}

pub fn local_state(p: Option<&LabProgress>) -> LocalState {
    match p {
        None => LocalState::NotStarted,
        Some(p) if p.finished => LocalState::Finished,
        Some(p) if *p == LabProgress::default() => LocalState::NotStarted,
        Some(_) => LocalState::InProgress,
    }
}

/// Loads progress. A missing file is an empty progress. A broken file is an
/// error, so the owner's data is never silently overwritten.
pub fn load(path: &Path) -> Result<Progress, String> {
    if !path.exists() {
        return Ok(Progress::default());
    }
    let text = fs::read_to_string(path).map_err(|e| format!("{}: {e}", path.display()))?;
    serde_json::from_str(&text).map_err(|e| format!("{}: {e}", path.display()))
}

pub fn save(path: &Path, progress: &Progress) -> Result<(), String> {
    let text = serde_json::to_string_pretty(progress).map_err(|e| e.to_string())?;
    let tmp = path.with_extension("json.tmp");
    let write = || -> std::io::Result<()> {
        let mut f = fs::File::create(&tmp)?;
        f.write_all(text.as_bytes())?;
        f.write_all(b"\n")?;
        f.sync_all()?;
        fs::rename(&tmp, path)
    };
    write().map_err(|e| format!("{}: {e}", path.display()))
}

/// Stores a value unless the variable is secret. Returns whether it was kept.
pub fn set_value(lab: &mut LabProgress, guide: &Guide, key: &str, value: &str) -> bool {
    if guide.variables.iter().any(|v| v.key == key && v.secret) {
        lab.values.remove(key);
        return false;
    }
    if value.is_empty() {
        lab.values.remove(key);
    } else {
        lab.values.insert(key.to_string(), value.to_string());
    }
    true
}

/// Drops any stored secret, for example from a hand-edited file.
pub fn strip_secrets(lab: &mut LabProgress, guide: &Guide) {
    for v in guide.variables.iter().filter(|v| v.secret) {
        lab.values.remove(&v.key);
    }
}

pub fn toggle<T: PartialEq>(list: &mut Vec<T>, item: T) {
    if let Some(i) = list.iter().position(|x| *x == item) {
        list.remove(i);
    } else {
        list.push(item);
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::library::{discover, load_guide};
    use std::path::PathBuf;

    fn demo_guide() -> Guide {
        let root = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("tests/fixtures");
        let (certs, _) = discover(&root);
        load_guide(&certs[0], &certs[0].labs[0]).unwrap()
    }

    fn temp_file(name: &str) -> PathBuf {
        let dir = std::env::temp_dir().join(format!("lab_guide_test_{}", std::process::id()));
        fs::create_dir_all(&dir).unwrap();
        dir.join(name)
    }

    #[test]
    fn round_trip_keeps_everything() {
        let guide = demo_guide();
        let mut p = Progress::default();
        let lab = p.labs.entry("lab_100".to_string()).or_default();
        assert!(set_value(lab, &guide, "project_0.project_id", "demo-123"));
        lab.done_steps.push("1:1".to_string());
        lab.done_sections.push(1);
        lab.checkpoints
            .insert("1".to_string(), "failed".to_string());
        lab.timer_started_at = Some("2026-12-18T12:00:00+00:00".to_string());
        let path = temp_file("round_trip.json");
        save(&path, &p).unwrap();
        assert!(!path.with_extension("json.tmp").exists());
        let back = load(&path).unwrap();
        assert_eq!(back.labs["lab_100"], p.labs["lab_100"]);
        fs::remove_file(path).unwrap();
    }

    #[test]
    fn save_replaces_an_existing_file() {
        let path = temp_file("replace.json");
        fs::write(&path, "old").unwrap();
        save(&path, &Progress::default()).unwrap();
        assert!(load(&path).unwrap().labs.is_empty());
        fs::remove_file(path).unwrap();
    }

    #[test]
    fn missing_file_is_empty_and_broken_file_is_an_error() {
        assert!(load(&temp_file("absent.json")).unwrap().labs.is_empty());
        let bad = temp_file("bad.json");
        fs::write(&bad, "{not json").unwrap();
        assert!(load(&bad).is_err());
        fs::remove_file(bad).unwrap();
    }

    #[test]
    fn secret_is_never_saved() {
        let guide = demo_guide();
        let mut lab = LabProgress::default();
        assert!(!set_value(&mut lab, &guide, "user_0.password", "hunter2"));
        assert!(lab.values.is_empty());
        let mut p = Progress::default();
        lab.values
            .insert("user_0.password".to_string(), "hunter2".to_string());
        strip_secrets(&mut lab, &guide);
        p.labs.insert("lab_100".to_string(), lab);
        let path = temp_file("secret.json");
        save(&path, &p).unwrap();
        assert!(!fs::read_to_string(&path).unwrap().contains("hunter2"));
        fs::remove_file(path).unwrap();
    }

    #[test]
    fn local_state_follows_the_data() {
        assert_eq!(local_state(None), LocalState::NotStarted);
        let mut lab = LabProgress::default();
        assert_eq!(local_state(Some(&lab)), LocalState::NotStarted);
        lab.done_sections.push(0);
        assert_eq!(local_state(Some(&lab)), LocalState::InProgress);
        lab.finished = true;
        assert_eq!(local_state(Some(&lab)), LocalState::Finished);
    }

    #[test]
    fn toggle_adds_and_removes() {
        let mut v = vec![1];
        toggle(&mut v, 2);
        assert_eq!(v, [1, 2]);
        toggle(&mut v, 1);
        assert_eq!(v, [2]);
    }
}
