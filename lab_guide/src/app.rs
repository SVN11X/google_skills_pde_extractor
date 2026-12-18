//! The egui window: library, lab header, data form, timer, sections and blocks.
//! The UI only reads state while drawing. Changes are collected as actions and
//! applied afterwards, then progress.json is written.

use crate::library::{self, Certification};
use crate::locale::Locale;
use crate::model::{Block, Guide, IndexLab, LabProgress, LabState, Progress};
use crate::progress::{self, LocalState};
use crate::text::{self, Inline, Resolved, Segment, Style, Vars};
use crate::timer;
use eframe::egui::{self, Color32, RichText};
use std::collections::{HashMap, HashSet};
use std::path::Path;
use std::time::{Duration, SystemTime, UNIX_EPOCH};

const MISSING_BG: Color32 = Color32::from_rgb(255, 214, 102);
const VALUE_BG: Color32 = Color32::from_rgb(190, 228, 190);
const SECRET_BG: Color32 = Color32::from_rgb(255, 170, 120);
const DARK_TEXT: Color32 = Color32::from_rgb(20, 20, 20);
const GOOD: Color32 = Color32::from_rgb(60, 170, 80);
const BAD: Color32 = Color32::from_rgb(220, 80, 60);
const BLUE: Color32 = Color32::from_rgb(70, 140, 220);

struct CertState {
    cert: Certification,
    progress: Progress,
    writable: bool,
}

struct OpenLab {
    cert: usize,
    key: String,
    guide: Guide,
    secrets: HashSet<String>,
    labels: HashMap<String, String>,
    section: usize,
    quiz: HashMap<(usize, usize), usize>,
}

enum Action {
    OpenLab(usize, usize),
    Back,
    Dismiss(usize),
    SelectSection(usize),
    SetValue(String, String),
    ToggleStep(String),
    ToggleSection(usize),
    SetCheckpoint(u32, Option<&'static str>),
    StartTimer,
    ResetTimer,
    SetFinished(bool),
    Quiz(usize, usize, usize),
}

pub struct App {
    loc: Locale,
    certs: Vec<CertState>,
    open: Option<OpenLab>,
    messages: Vec<String>,
}

pub fn run(root: &Path) -> Result<(), String> {
    let loc = Locale::load();
    let (certs, errors) = library::discover(root);
    let mut messages: Vec<String> = errors.iter().map(|e| loc.tf("index_error", &[e])).collect();
    let mut states = Vec::new();
    for cert in certs {
        let (progress, writable) = match progress::load(&cert.progress_path()) {
            Ok(p) => (p, true),
            Err(e) => {
                messages.push(loc.tf("progress_error", &[&cert.name, &e]));
                (Progress::default(), false)
            }
        };
        states.push(CertState {
            cert,
            progress,
            writable,
        });
    }
    let title = loc.t("app_title").to_string();
    let app = App {
        loc,
        certs: states,
        open: None,
        messages,
    };
    let options = eframe::NativeOptions {
        viewport: egui::ViewportBuilder::default()
            .with_title(title.clone())
            .with_inner_size([1200.0, 760.0])
            .with_min_inner_size([800.0, 500.0])
            .with_maximized(true),
        ..Default::default()
    };
    eframe::run_native(&title, options, Box::new(|_| Ok(Box::new(app)))).map_err(|e| e.to_string())
}

fn now_secs() -> i64 {
    SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map_or(0, |d| i64::try_from(d.as_secs()).unwrap_or(0))
}

impl eframe::App for App {
    fn ui(&mut self, ui: &mut egui::Ui, _frame: &mut eframe::Frame) {
        let mut actions = Vec::new();
        self.messages_bar(ui, &mut actions);
        if self.open.is_some() {
            self.lab_view(ui, &mut actions);
        } else {
            self.library_view(ui, &mut actions);
        }
        let changed = actions.iter().any(Self::changes_progress);
        for action in actions {
            self.apply(action);
        }
        if changed {
            self.save_open();
        }
    }
}

impl App {
    fn changes_progress(action: &Action) -> bool {
        !matches!(
            action,
            Action::OpenLab(..)
                | Action::Back
                | Action::Dismiss(_)
                | Action::SelectSection(_)
                | Action::Quiz(..)
        )
    }

    fn lab_progress_mut(&mut self) -> Option<&mut LabProgress> {
        let open = self.open.as_ref()?;
        let state = self.certs.get_mut(open.cert)?;
        Some(state.progress.labs.entry(open.key.clone()).or_default())
    }

    fn apply(&mut self, action: Action) {
        match action {
            Action::OpenLab(cert, lab) => self.open_lab(cert, lab),
            Action::Back => self.open = None,
            Action::Dismiss(i) => {
                if i < self.messages.len() {
                    self.messages.remove(i);
                }
            }
            Action::SelectSection(i) => {
                if let Some(open) = self.open.as_mut() {
                    open.section = i;
                }
            }
            Action::Quiz(section, block, option) => {
                if let Some(open) = self.open.as_mut() {
                    open.quiz.insert((section, block), option);
                }
            }
            Action::SetValue(key, value) => {
                if let Some(guide) = self.open.as_ref().map(|o| o.guide.clone())
                    && let Some(lab) = self.lab_progress_mut()
                {
                    progress::set_value(lab, &guide, &key, &value);
                }
            }
            Action::ToggleStep(key) => {
                if let Some(lab) = self.lab_progress_mut() {
                    progress::toggle(&mut lab.done_steps, key);
                }
            }
            Action::ToggleSection(i) => {
                if let Some(lab) = self.lab_progress_mut() {
                    progress::toggle(&mut lab.done_sections, i);
                }
            }
            Action::SetCheckpoint(step, result) => {
                if let Some(lab) = self.lab_progress_mut() {
                    match result {
                        Some(r) => lab.checkpoints.insert(step.to_string(), r.to_string()),
                        None => lab.checkpoints.remove(&step.to_string()),
                    };
                }
            }
            Action::StartTimer => {
                if let Some(lab) = self.lab_progress_mut() {
                    lab.timer_started_at = Some(timer::format_iso(now_secs()));
                }
            }
            Action::ResetTimer => {
                if let Some(lab) = self.lab_progress_mut() {
                    lab.timer_started_at = None;
                }
            }
            Action::SetFinished(done) => {
                if let Some(lab) = self.lab_progress_mut() {
                    lab.finished = done;
                }
            }
        }
    }

    fn open_lab(&mut self, cert: usize, lab_index: usize) {
        let Some(state) = self.certs.get(cert) else {
            return;
        };
        let Some(lab) = state.cert.labs.get(lab_index) else {
            return;
        };
        match library::load_guide(&state.cert, lab) {
            Ok(guide) => {
                let secrets: HashSet<String> = guide
                    .variables
                    .iter()
                    .filter(|v| v.secret)
                    .map(|v| v.key.clone())
                    .collect();
                let labels = guide
                    .variables
                    .iter()
                    .map(|v| (v.key.clone(), v.label.clone()))
                    .collect();
                let key = lab.key.clone();
                if let Some(lp) = self.certs[cert].progress.labs.get_mut(&key) {
                    progress::strip_secrets(lp, &guide);
                }
                self.open = Some(OpenLab {
                    cert,
                    key,
                    guide,
                    secrets,
                    labels,
                    section: 0,
                    quiz: HashMap::new(),
                });
            }
            Err(e) => {
                let msg = self.loc.tf("load_error", &[&e]);
                self.messages.push(msg);
            }
        }
    }

    fn save_open(&mut self) {
        let Some(open) = self.open.as_ref() else {
            return;
        };
        let state = &self.certs[open.cert];
        if !state.writable {
            return;
        }
        if let Err(e) = progress::save(&state.cert.progress_path(), &state.progress) {
            let msg = self.loc.tf("save_error", &[&e]);
            self.messages.push(msg);
        }
    }

    fn messages_bar(&self, ui: &mut egui::Ui, actions: &mut Vec<Action>) {
        if self.messages.is_empty() {
            return;
        }
        egui::Panel::bottom("messages").show(ui, |ui| {
            for (i, msg) in self.messages.iter().enumerate() {
                ui.horizontal_wrapped(|ui| {
                    ui.colored_label(BAD, msg);
                    if ui.small_button(self.loc.t("dismiss")).clicked() {
                        actions.push(Action::Dismiss(i));
                    }
                });
            }
        });
    }

    fn library_view(&self, ui: &mut egui::Ui, actions: &mut Vec<Action>) {
        let loc = &self.loc;
        egui::CentralPanel::default().show(ui, |ui| {
            ui.heading(loc.t("library_title"));
            if self.certs.is_empty() {
                ui.label(loc.t("library_empty"));
            }
            egui::ScrollArea::vertical()
                .auto_shrink(false)
                .show(ui, |ui| {
                    for (ci, state) in self.certs.iter().enumerate() {
                        egui::CollapsingHeader::new(RichText::new(&state.cert.name).strong())
                            .id_salt(("cert", ci))
                            .default_open(true)
                            .show(ui, |ui| {
                                for (mi, run) in module_runs(&state.cert.labs).iter().enumerate() {
                                    let title = match (run.index, run.title.as_deref()) {
                                        (Some(i), Some(t)) => {
                                            loc.tf("module_label", &[&i.to_string(), t])
                                        }
                                        _ => loc.t("module_unknown").to_string(),
                                    };
                                    egui::CollapsingHeader::new(title)
                                        .id_salt(("module", ci, mi))
                                        .default_open(true)
                                        .show(ui, |ui| {
                                            for &li in &run.labs {
                                                self.library_row(ui, actions, ci, li, state);
                                            }
                                        });
                                }
                            });
                    }
                });
        });
    }

    fn library_row(
        &self,
        ui: &mut egui::Ui,
        actions: &mut Vec<Action>,
        ci: usize,
        li: usize,
        state: &CertState,
    ) {
        let loc = &self.loc;
        let lab = &state.cert.labs[li];
        let local = progress::local_state(state.progress.labs.get(&lab.key));
        let local_text = match local {
            LocalState::NotStarted => loc.t("state_not_started"),
            LocalState::InProgress => loc.t("state_in_progress"),
            LocalState::Finished => loc.t("state_finished"),
        };
        ui.horizontal_wrapped(|ui| {
            let built = lab.state == LabState::Built;
            if ui
                .add_enabled(built, egui::Button::new(loc.t("open_guide")))
                .clicked()
            {
                actions.push(Action::OpenLab(ci, li));
            }
            ui.label(RichText::new(&lab.title).strong());
            ui.label(format!("({local_text})"));
            match lab.state {
                LabState::Missing => {
                    ui.colored_label(MISSING_BG, loc.t("lab_missing"));
                }
                LabState::Captured => {
                    ui.colored_label(MISSING_BG, loc.t("lab_captured"));
                }
                LabState::Built => {}
            }
        });
    }

    fn lab_view(&self, ui: &mut egui::Ui, actions: &mut Vec<Action>) {
        let Some(open) = self.open.as_ref() else {
            return;
        };
        let loc = &self.loc;
        let state = &self.certs[open.cert];
        let lp = state
            .progress
            .labs
            .get(&open.key)
            .cloned()
            .unwrap_or_default();
        let ctx = Ctx {
            loc,
            vars: Vars {
                values: &lp.values,
                secrets: &open.secrets,
            },
            labels: &open.labels,
        };
        let source_url = open
            .guide
            .source_url
            .clone()
            .or_else(|| lab_url(&state.cert.labs, &open.key));

        egui::Panel::top("lab_header").show(ui, |ui| {
            ui.horizontal(|ui| {
                if ui.button(loc.t("back_to_library")).clicked() {
                    actions.push(Action::Back);
                }
                if let Some(url) = &source_url
                    && ui.button(loc.t("open_lab_page")).clicked()
                    && text::is_web_url(url)
                {
                    ui.ctx().open_url(egui::OpenUrl::new_tab(url));
                }
            });
            ui.heading(&open.guide.title);
            let unknown = loc.t("meta_unknown");
            let code = open.guide.code.as_deref().unwrap_or(unknown);
            let duration = open
                .guide
                .duration_minutes
                .map_or_else(|| unknown.to_string(), |m| m.to_string());
            let level = open.guide.level.as_deref().unwrap_or(unknown);
            ui.label(format!(
                "{}   {}   {}",
                loc.tf("meta_code", &[code]),
                loc.tf("meta_duration", &[&duration]),
                loc.tf("meta_level", &[level])
            ));
        });

        egui::Panel::left("sections")
            .default_size(260.0)
            .show(ui, |ui| {
                ui.heading(loc.t("sections_title"));
                egui::ScrollArea::vertical().show(ui, |ui| {
                    for (i, section) in open.guide.sections.iter().enumerate() {
                        ui.horizontal(|ui| {
                            let mut done = lp.done_sections.contains(&i);
                            if ui
                                .checkbox(&mut done, "")
                                .on_hover_text(loc.t("section_done"))
                                .changed()
                            {
                                actions.push(Action::ToggleSection(i));
                            }
                            if ui
                                .selectable_label(open.section == i, &section.title)
                                .clicked()
                            {
                                actions.push(Action::SelectSection(i));
                            }
                        });
                    }
                });
            });

        egui::Panel::right("side")
            .default_size(320.0)
            .show(ui, |ui| {
                egui::ScrollArea::vertical().show(ui, |ui| {
                    self.timer_panel(ui, actions, open, &lp);
                    ui.separator();
                    self.data_form(ui, actions, open, &lp);
                    ui.separator();
                    let mut finished = lp.finished;
                    if ui.checkbox(&mut finished, loc.t("lab_finished")).changed() {
                        actions.push(Action::SetFinished(finished));
                    }
                });
            });

        egui::CentralPanel::default().show(ui, |ui| {
            egui::ScrollArea::vertical()
                .auto_shrink(false)
                .show(ui, |ui| {
                    let Some(section) = open.guide.sections.get(open.section) else {
                        return;
                    };
                    ui.heading(&section.title);
                    for (bi, block) in section.blocks.iter().enumerate() {
                        ui.add_space(6.0);
                        block_view(ui, actions, &ctx, open, &lp, bi, block);
                    }
                });
        });
    }

    fn timer_panel(
        &self,
        ui: &mut egui::Ui,
        actions: &mut Vec<Action>,
        open: &OpenLab,
        lp: &LabProgress,
    ) {
        let loc = &self.loc;
        ui.heading(loc.t("timer_title"));
        let started = lp.timer_started_at.as_deref().and_then(timer::parse_iso);
        let Some(started) = started else {
            ui.label(loc.t("timer_hint"));
            if ui.button(loc.t("timer_start")).clicked() {
                actions.push(Action::StartTimer);
            }
            return;
        };
        let minutes = open.guide.duration_minutes.unwrap_or(0);
        let remaining = timer::remaining_secs(started, now_secs(), minutes);
        ui.label(
            RichText::new(loc.tf("time_left", &[&timer::format_clock(remaining)]))
                .size(20.0)
                .strong(),
        );
        if remaining <= 0 {
            ui.colored_label(BAD, loc.t("timer_expired"));
        } else {
            if timer::is_warning(remaining) {
                ui.colored_label(MISSING_BG, loc.t("timer_warning"));
            }
            ui.ctx().request_repaint_after(Duration::from_secs(1));
        }
        if ui.button(loc.t("timer_reset")).clicked() {
            actions.push(Action::ResetTimer);
        }
    }

    fn data_form(
        &self,
        ui: &mut egui::Ui,
        actions: &mut Vec<Action>,
        open: &OpenLab,
        lp: &LabProgress,
    ) {
        let loc = &self.loc;
        ui.heading(loc.t("data_title"));
        ui.label(loc.t("data_hint"));
        for var in &open.guide.variables {
            if var.secret {
                ui.colored_label(SECRET_BG, loc.tf("secret_reminder", &[&var.label]));
                continue;
            }
            ui.label(&var.label);
            let mut value = lp.values.get(&var.key).cloned().unwrap_or_default();
            if ui.text_edit_singleline(&mut value).changed() {
                actions.push(Action::SetValue(var.key.clone(), value));
            }
        }
    }
}

struct ModuleRun {
    index: Option<u32>,
    title: Option<String>,
    labs: Vec<usize>,
}

/// Groups neighbouring labs of the same module, keeping path order.
fn module_runs(labs: &[IndexLab]) -> Vec<ModuleRun> {
    let mut runs: Vec<ModuleRun> = Vec::new();
    for (i, lab) in labs.iter().enumerate() {
        match runs.last_mut() {
            Some(run) if run.index == lab.module_index && run.title == lab.module_title => {
                run.labs.push(i);
            }
            _ => runs.push(ModuleRun {
                index: lab.module_index,
                title: lab.module_title.clone(),
                labs: vec![i],
            }),
        }
    }
    runs
}

fn lab_url(labs: &[IndexLab], key: &str) -> Option<String> {
    labs.iter()
        .find(|l| l.key == key)
        .and_then(|l| l.source_url.clone())
}

struct Ctx<'a> {
    loc: &'a Locale,
    vars: Vars<'a>,
    labels: &'a HashMap<String, String>,
}

impl Ctx<'_> {
    fn label_of(&self, key: &str) -> String {
        self.labels
            .get(key)
            .cloned()
            .unwrap_or_else(|| key.to_string())
    }
}

fn marked(text: &str, bg: Color32) -> RichText {
    RichText::new(text).color(DARK_TEXT).background_color(bg)
}

/// Draws text with the markdown subset and shows every variable.
fn rich(ui: &mut egui::Ui, ctx: &Ctx, source: &str) {
    ui.horizontal_wrapped(|ui| {
        ui.spacing_mut().item_spacing.x = 0.0;
        for inline in text::parse_inline(source) {
            inline_view(ui, ctx, &inline);
        }
    });
}

fn inline_view(ui: &mut egui::Ui, ctx: &Ctx, inline: &Inline) {
    if let Style::Link(url) = &inline.style {
        if text::is_web_url(url) {
            ui.hyperlink_to(&inline.text, url);
        } else {
            ui.label(&inline.text);
        }
        return;
    }
    for seg in text::segments(&inline.text, &ctx.vars) {
        match seg {
            Segment::Plain(t) => {
                let rt = match inline.style {
                    Style::Bold => RichText::new(t).strong(),
                    Style::Code => RichText::new(t).monospace(),
                    _ => RichText::new(t),
                };
                ui.label(rt);
            }
            Segment::Var { key, resolved } => {
                let label = ctx.label_of(&key);
                let rt = match resolved {
                    Resolved::Value(v) => marked(&v, VALUE_BG),
                    Resolved::Missing => marked(&ctx.loc.tf("var_missing", &[&label]), MISSING_BG),
                    Resolved::Secret => marked(&ctx.loc.tf("var_secret", &[&label]), SECRET_BG),
                };
                ui.label(rt.monospace());
            }
        }
    }
}

fn code_job(ctx: &Ctx, source: &str) -> egui::text::LayoutJob {
    let font = egui::FontId::monospace(13.0);
    let mut job = egui::text::LayoutJob::default();
    for seg in text::segments(source, &ctx.vars) {
        let (t, color, bg) = match seg {
            Segment::Plain(t) => (t, Color32::PLACEHOLDER, Color32::TRANSPARENT),
            Segment::Var { key, resolved } => {
                let label = ctx.label_of(&key);
                match resolved {
                    Resolved::Value(v) => (v, DARK_TEXT, VALUE_BG),
                    Resolved::Missing => (format!("{{{{{label}}}}}"), DARK_TEXT, MISSING_BG),
                    Resolved::Secret => (format!("{{{{{label}}}}}"), DARK_TEXT, SECRET_BG),
                }
            }
        };
        job.append(
            &t,
            0.0,
            egui::TextFormat {
                font_id: font.clone(),
                color,
                background: bg,
                ..Default::default()
            },
        );
    }
    job
}

fn block_view(
    ui: &mut egui::Ui,
    actions: &mut Vec<Action>,
    ctx: &Ctx,
    open: &OpenLab,
    lp: &LabProgress,
    bi: usize,
    block: &Block,
) {
    let loc = ctx.loc;
    match block {
        Block::Paragraph { text } => rich(ui, ctx, text),
        Block::Bullet { text } => {
            ui.horizontal_wrapped(|ui| {
                ui.label("\u{2022}");
                rich(ui, ctx, text);
            });
        }
        Block::Heading { level, text } => {
            let size = match level {
                0..=2 => 22.0,
                3 => 18.0,
                _ => 16.0,
            };
            ui.label(RichText::new(text).size(size).strong());
        }
        Block::Step { number, text } => {
            let key = format!("{}:{bi}", open.section);
            let mut done = lp.done_steps.contains(&key);
            ui.horizontal_wrapped(|ui| {
                if ui.checkbox(&mut done, loc.t("step_done")).changed() {
                    actions.push(Action::ToggleStep(key.clone()));
                }
                ui.label(RichText::new(format!("{number}.")).strong());
                rich(ui, ctx, text);
            });
        }
        Block::Code { role, text, .. } => code_view(ui, ctx, role, text),
        Block::Note { tone, text } => {
            let (title, color) = match tone.as_str() {
                "warning" => (loc.t("note_warning"), Color32::from_rgb(230, 150, 40)),
                "info" => (loc.t("note_info"), BLUE),
                _ => (loc.t("note_callout"), Color32::from_rgb(140, 110, 200)),
            };
            egui::Frame::group(ui.style())
                .stroke(egui::Stroke::new(1.5, color))
                .show(ui, |ui| {
                    ui.label(RichText::new(title).color(color).strong());
                    rich(ui, ctx, text);
                });
        }
        Block::Image { alt, src } => {
            let alt = if alt.is_empty() {
                loc.t("image_no_alt")
            } else {
                alt
            };
            ui.horizontal_wrapped(|ui| {
                ui.label(loc.tf("image_label", &[alt]));
                if text::is_web_url(src) {
                    ui.hyperlink_to(loc.t("image_open"), src);
                }
            });
        }
        Block::Checkpoint { step, title } => checkpoint_view(ui, actions, loc, lp, *step, title),
        Block::Quiz {
            stem,
            options,
            answer_index,
        } => {
            let chosen = open.quiz.get(&(open.section, bi)).copied();
            egui::Frame::group(ui.style()).show(ui, |ui| {
                ui.label(RichText::new(loc.t("quiz_title")).strong());
                ui.label(loc.t("quiz_not_graded"));
                rich(ui, ctx, stem);
                for (oi, option) in options.iter().enumerate() {
                    if ui.selectable_label(chosen == Some(oi), option).clicked() {
                        actions.push(Action::Quiz(open.section, bi, oi));
                    }
                }
                if let Some(c) = chosen {
                    if c == *answer_index {
                        ui.colored_label(GOOD, loc.t("quiz_right"));
                    } else {
                        ui.colored_label(BAD, loc.t("quiz_wrong"));
                    }
                }
            });
        }
        Block::Table { header, rows } => {
            egui::Frame::group(ui.style()).show(ui, |ui| {
                egui::Grid::new(("table", open.section, bi))
                    .striped(true)
                    .num_columns(header.len().max(1))
                    .show(ui, |ui| {
                        if !header.is_empty() {
                            for cell in header {
                                ui.label(RichText::new(cell).strong());
                            }
                            ui.end_row();
                        }
                        for row in rows {
                            for cell in row {
                                rich(ui, ctx, cell);
                            }
                            ui.end_row();
                        }
                    });
            });
        }
        Block::Unknown => {}
    }
}

fn code_view(ui: &mut egui::Ui, ctx: &Ctx, role: &str, source: &str) {
    let loc = ctx.loc;
    let is_output = role == "output";
    egui::Frame::group(ui.style()).show(ui, |ui| {
        ui.set_width(ui.available_width());
        ui.horizontal(|ui| {
            let title = if is_output {
                loc.t("code_output")
            } else if role == "command" {
                loc.t("code_command")
            } else {
                loc.t("code_file")
            };
            ui.label(RichText::new(title).strong());
            if !is_output
                && ui
                    .button(loc.t("copy"))
                    .on_hover_text(loc.t("copied_hint"))
                    .clicked()
            {
                ui.ctx().copy_text(text::substitute(source, &ctx.vars));
            }
        });
        if is_output {
            ui.label(RichText::new(loc.t("code_output_hint")).italics());
        }
        ui.add(egui::Label::new(code_job(ctx, source)).selectable(true));
        let missing = text::missing_keys(source, &ctx.vars);
        if !missing.is_empty() {
            let names: Vec<String> = missing.iter().map(|k| ctx.label_of(k)).collect();
            ui.colored_label(MISSING_BG, loc.tf("missing_in_code", &[&names.join(", ")]));
        }
    });
}

fn checkpoint_view(
    ui: &mut egui::Ui,
    actions: &mut Vec<Action>,
    loc: &Locale,
    lp: &LabProgress,
    step: u32,
    title: &str,
) {
    let result = lp.checkpoints.get(&step.to_string()).map(String::as_str);
    egui::Frame::group(ui.style())
        .stroke(egui::Stroke::new(1.5, BLUE))
        .show(ui, |ui| {
            ui.set_width(ui.available_width());
            ui.label(RichText::new(loc.tf("checkpoint_title", &[title])).strong());
            ui.label(loc.t("checkpoint_instruction"));
            ui.horizontal(|ui| {
                if ui.button(loc.t("checkpoint_passed")).clicked() {
                    actions.push(Action::SetCheckpoint(step, Some("passed")));
                }
                if ui.button(loc.t("checkpoint_failed")).clicked() {
                    actions.push(Action::SetCheckpoint(step, Some("failed")));
                }
                if result.is_some() && ui.small_button(loc.t("checkpoint_clear")).clicked() {
                    actions.push(Action::SetCheckpoint(step, None));
                }
            });
            match result {
                Some("passed") => {
                    ui.colored_label(GOOD, loc.t("checkpoint_status_passed"));
                }
                Some("failed") => {
                    ui.colored_label(BAD, loc.t("checkpoint_status_failed"));
                    ui.label(RichText::new(loc.t("hints_title")).strong());
                    for key in ["hint_1", "hint_2", "hint_3"] {
                        ui.label(format!("\u{2022} {}", loc.t(key)));
                    }
                }
                _ => {}
            }
        });
}
