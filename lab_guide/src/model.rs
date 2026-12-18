//! Serde types for the lab guide files. The format is defined in
//! docs/specs/lab-guide.md.

use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;

/// `certifications/<cert>/labs/index.json`: every lab of one certification.
#[derive(Debug, Clone, Deserialize)]
pub struct Index {
    pub certification: String,
    #[serde(default)]
    pub labs: Vec<IndexLab>,
}

#[derive(Debug, Clone, Deserialize)]
pub struct IndexLab {
    pub key: String,
    pub title: String,
    #[serde(default)]
    pub source_url: Option<String>,
    #[serde(default)]
    pub module_index: Option<u32>,
    #[serde(default)]
    pub module_title: Option<String>,
    pub state: LabState,
    #[serde(default)]
    pub guide: Option<String>,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum LabState {
    Missing,
    Captured,
    Built,
}

/// `<lab_key>/lab_guide.json`.
#[derive(Debug, Clone, Deserialize)]
pub struct Guide {
    pub title: String,
    #[serde(default)]
    pub code: Option<String>,
    #[serde(default)]
    pub source_url: Option<String>,
    #[serde(default)]
    pub duration_minutes: Option<u32>,
    #[serde(default)]
    pub level: Option<String>,
    #[serde(default)]
    pub variables: Vec<Variable>,
    #[serde(default)]
    pub sections: Vec<Section>,
}

#[derive(Debug, Clone, Deserialize)]
pub struct Variable {
    pub key: String,
    pub label: String,
    #[serde(default)]
    pub secret: bool,
}

#[derive(Debug, Clone, Deserialize)]
pub struct Section {
    pub title: String,
    #[serde(default)]
    pub blocks: Vec<Block>,
}

/// One piece of a section. Types the app does not know are kept as `Unknown`
/// and not shown.
#[derive(Debug, Clone, Deserialize)]
#[serde(tag = "type", rename_all = "lowercase")]
pub enum Block {
    Paragraph {
        text: String,
    },
    Step {
        number: u32,
        text: String,
    },
    Code {
        role: String,
        text: String,
    },
    Note {
        tone: String,
        text: String,
    },
    Image {
        #[serde(default)]
        alt: String,
        #[serde(default)]
        src: String,
    },
    Checkpoint {
        step: u32,
        title: String,
    },
    Quiz {
        stem: String,
        options: Vec<String>,
        answer_index: usize,
    },
    Heading {
        level: u8,
        text: String,
    },
    Bullet {
        text: String,
    },
    Table {
        #[serde(default)]
        header: Vec<String>,
        #[serde(default)]
        rows: Vec<Vec<String>>,
    },
    #[serde(other)]
    Unknown,
}

/// `certifications/<cert>/labs/progress.json`, written by the app only.
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Progress {
    pub format_version: u32,
    #[serde(default)]
    pub labs: BTreeMap<String, LabProgress>,
}

impl Default for Progress {
    fn default() -> Self {
        Progress {
            format_version: 1,
            labs: BTreeMap::new(),
        }
    }
}

#[derive(Debug, Clone, Default, Serialize, Deserialize, PartialEq, Eq)]
pub struct LabProgress {
    #[serde(default)]
    pub values: BTreeMap<String, String>,
    /// Keys are `<section index>:<block index>` of a step block.
    #[serde(default)]
    pub done_steps: Vec<String>,
    #[serde(default)]
    pub done_sections: Vec<usize>,
    /// Keys are the checkpoint step number. Values are `passed` or `failed`.
    #[serde(default)]
    pub checkpoints: BTreeMap<String, String>,
    #[serde(default)]
    pub timer_started_at: Option<String>,
    #[serde(default)]
    pub finished: bool,
}
