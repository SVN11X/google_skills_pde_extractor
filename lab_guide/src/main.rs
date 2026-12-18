//! Lab guide: a desktop app that walks the owner through a Google Skills lab
//! done by hand. It never clicks, submits or runs anything.

mod app;
mod library;
mod locale;
mod model;
mod progress;
mod text;
mod timer;

use std::path::PathBuf;
use std::process::ExitCode;

const HELP: &str = "\
lab-guide: step by step guide for Google Skills labs done by hand.

Usage: lab-guide [--root <dir>]

Options:
  --root <dir>   Folder that contains certifications/. Default: walk up from
                 the current folder, then from the executable folder.
  -h, --help     Show this help.

Exit codes:
  0  The app closed normally, or help was shown.
  2  Bad arguments.
  3  No certifications folder was found.
  4  The window could not start.
";

#[derive(Debug, PartialEq, Eq)]
enum Command {
    Help,
    Run { root: Option<PathBuf> },
}

fn parse_args(args: &[String]) -> Result<Command, String> {
    let mut root = None;
    let mut iter = args.iter();
    while let Some(arg) = iter.next() {
        match arg.as_str() {
            "-h" | "--help" => return Ok(Command::Help),
            "--root" => {
                let value = iter.next().ok_or("--root needs a folder")?;
                root = Some(PathBuf::from(value));
            }
            other => return Err(format!("unknown argument: {other}")),
        }
    }
    Ok(Command::Run { root })
}

fn resolve_root(given: Option<PathBuf>) -> Option<PathBuf> {
    match given {
        Some(dir) => dir.join("certifications").is_dir().then_some(dir),
        None => {
            let mut starts = Vec::new();
            if let Ok(cwd) = std::env::current_dir() {
                starts.push(cwd);
            }
            if let Some(dir) = std::env::current_exe()
                .ok()
                .and_then(|p| p.parent().map(PathBuf::from))
            {
                starts.push(dir);
            }
            library::find_root(&starts)
        }
    }
}

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let root = match parse_args(&args) {
        Ok(Command::Help) => {
            print!("{HELP}");
            return ExitCode::SUCCESS;
        }
        Ok(Command::Run { root }) => root,
        Err(message) => {
            eprintln!("lab-guide: {message}\n\n{HELP}");
            return ExitCode::from(2);
        }
    };
    let Some(root) = resolve_root(root) else {
        eprintln!("lab-guide: no certifications folder found. Use --root <dir>.");
        return ExitCode::from(3);
    };
    match app::run(&root) {
        Ok(()) => ExitCode::SUCCESS,
        Err(message) => {
            eprintln!("lab-guide: {message}");
            ExitCode::from(4)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn args(list: &[&str]) -> Vec<String> {
        list.iter().map(ToString::to_string).collect()
    }

    #[test]
    fn parses_arguments() {
        assert_eq!(parse_args(&args(&[])), Ok(Command::Run { root: None }));
        assert_eq!(parse_args(&args(&["--help"])), Ok(Command::Help));
        assert_eq!(
            parse_args(&args(&["--root", "x"])),
            Ok(Command::Run {
                root: Some(PathBuf::from("x"))
            })
        );
        assert!(parse_args(&args(&["--root"])).is_err());
        assert!(parse_args(&args(&["--nope"])).is_err());
    }

    #[test]
    fn root_needs_a_certifications_folder() {
        let fixtures = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("tests/fixtures");
        assert_eq!(resolve_root(Some(fixtures.clone())), Some(fixtures));
        assert_eq!(
            resolve_root(Some(std::env::temp_dir().join("lab_guide_none"))),
            None
        );
    }
}
