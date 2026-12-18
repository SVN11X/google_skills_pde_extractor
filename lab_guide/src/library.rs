//! Finding certifications and loading their labs from disk.

use crate::model::{Guide, Index, IndexLab};
use std::fs;
use std::path::{Path, PathBuf};

/// One certification with a `labs/index.json`.
#[derive(Debug, Clone)]
pub struct Certification {
    pub name: String,
    pub labs_dir: PathBuf,
    pub labs: Vec<IndexLab>,
}

impl Certification {
    pub fn progress_path(&self) -> PathBuf {
        self.labs_dir.join("progress.json")
    }
}

/// Walks up from each start folder until one has a `certifications/` folder.
pub fn find_root(starts: &[PathBuf]) -> Option<PathBuf> {
    starts.iter().find_map(|start| {
        start
            .ancestors()
            .find(|dir| dir.join("certifications").is_dir())
            .map(Path::to_path_buf)
    })
}

/// Reads every `certifications/*/labs/index.json`, sorted by folder name.
/// Returns the certifications and one message per index that could not be read.
pub fn discover(root: &Path) -> (Vec<Certification>, Vec<String>) {
    let mut certs = Vec::new();
    let mut errors = Vec::new();
    let Ok(entries) = fs::read_dir(root.join("certifications")) else {
        return (certs, errors);
    };
    let mut dirs: Vec<PathBuf> = entries
        .filter_map(Result::ok)
        .map(|e| e.path())
        .filter(|p| p.join("labs").join("index.json").is_file())
        .collect();
    dirs.sort();
    for dir in dirs {
        let labs_dir = dir.join("labs");
        let index_path = labs_dir.join("index.json");
        let parsed = fs::read_to_string(&index_path)
            .map_err(|e| e.to_string())
            .and_then(|t| serde_json::from_str::<Index>(&t).map_err(|e| e.to_string()));
        match parsed {
            Ok(index) => certs.push(Certification {
                name: index.certification,
                labs_dir,
                labs: index.labs,
            }),
            Err(e) => errors.push(format!("{}: {e}", index_path.display())),
        }
    }
    (certs, errors)
}

/// Loads the guide of a built lab. The guide path stays inside `labs_dir`.
pub fn load_guide(cert: &Certification, lab: &IndexLab) -> Result<Guide, String> {
    let rel = lab
        .guide
        .clone()
        .unwrap_or_else(|| format!("{}/lab_guide.json", lab.key));
    let rel_path = Path::new(&rel);
    if rel_path.is_absolute() || rel.contains("..") {
        return Err(format!("{rel}: path outside the labs folder"));
    }
    let path = cert.labs_dir.join(rel_path);
    let text = fs::read_to_string(&path).map_err(|e| format!("{}: {e}", path.display()))?;
    serde_json::from_str(&text).map_err(|e| format!("{}: {e}", path.display()))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::model::{Block, LabState};

    fn fixtures() -> PathBuf {
        Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/fixtures")
    }

    #[test]
    fn discovers_index_in_path_order() {
        let (certs, errors) = discover(&fixtures());
        assert!(errors.is_empty(), "{errors:?}");
        assert_eq!(certs.len(), 1);
        let cert = &certs[0];
        assert_eq!(cert.name, "demo_cert");
        let keys: Vec<_> = cert.labs.iter().map(|l| l.key.as_str()).collect();
        assert_eq!(keys, ["lab_100", "lab_200", "lab_300"]);
        let states: Vec<_> = cert.labs.iter().map(|l| l.state).collect();
        assert_eq!(
            states,
            [LabState::Built, LabState::Captured, LabState::Missing]
        );
        assert_eq!(cert.labs[0].module_index, Some(1));
        assert_eq!(cert.labs[2].module_index, None);
    }

    #[test]
    fn parses_guide() {
        let (certs, _) = discover(&fixtures());
        let guide = load_guide(&certs[0], &certs[0].labs[0]).unwrap();
        assert_eq!(guide.duration_minutes, Some(45));
        assert_eq!(guide.variables.len(), 3);
        assert!(guide.variables.iter().any(|v| v.secret));
        assert_eq!(guide.sections.len(), 2);
        let blocks = &guide.sections[1].blocks;
        assert!(blocks.iter().any(|b| matches!(b, Block::Checkpoint { .. })));
        assert!(blocks.iter().any(|b| matches!(b, Block::Quiz { .. })));
        assert!(blocks.iter().any(|b| matches!(b, Block::Unknown)));
        let tables: Vec<_> = blocks
            .iter()
            .filter_map(|b| match b {
                Block::Table { header, rows } => Some((header, rows)),
                _ => None,
            })
            .collect();
        assert_eq!(tables.len(), 2);
        assert_eq!(tables[0].0, &["Property", "Value"]);
        assert_eq!(tables[0].1.len(), 3);
        assert!(tables[1].0.is_empty());
    }

    #[test]
    fn table_cells_never_show_secrets() {
        use crate::text::{Vars, substitute};
        use std::collections::{BTreeMap, HashSet};
        let (certs, _) = discover(&fixtures());
        let guide = load_guide(&certs[0], &certs[0].labs[0]).unwrap();
        let Some(Block::Table { rows, .. }) = guide.sections[1]
            .blocks
            .iter()
            .find(|b| matches!(b, Block::Table { .. }))
        else {
            panic!("no table");
        };
        let mut values = BTreeMap::new();
        values.insert(
            "project_0.default_region".to_string(),
            "us-east1".to_string(),
        );
        values.insert("user_0.password".to_string(), "hunter2".to_string());
        let secrets: HashSet<String> = ["user_0.password".to_string()].into();
        let vars = Vars {
            values: &values,
            secrets: &secrets,
        };
        assert_eq!(substitute(&rows[1][1], &vars), "us-east1");
        assert_eq!(substitute(&rows[2][1], &vars), "{{user_0.password}}");
    }

    #[test]
    fn rejects_guide_path_outside_labs_folder() {
        let (certs, _) = discover(&fixtures());
        let mut lab = certs[0].labs[0].clone();
        lab.guide = Some("../../secret.json".to_string());
        assert!(load_guide(&certs[0], &lab).is_err());
    }

    #[test]
    fn finds_root_by_walking_up() {
        let deep = fixtures().join("certifications/demo_cert/labs/lab_100");
        assert_eq!(find_root(&[deep]), Some(fixtures()));
        let nowhere = std::env::temp_dir().join("lab_guide_no_such_dir_xyz");
        assert_eq!(
            find_root(&[nowhere]).filter(|r| r.starts_with(fixtures())),
            None
        );
    }
}
