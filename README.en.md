[Lee esta página en español](README.md)

# Google Skills PDE Extractor

It saves on your computer, in order, the material of a Google Skills course that your account can see, so you can study it with the help of an artificial intelligence.

![Before, the course is only on its web site. After, your computer also keeps the text of the videos, a study guide and what is missing.](docs/images/idea.en.svg)

## The idea in one minute

You are preparing the Google Cloud Professional Data Engineer certification. The course has many videos, pages and quizzes. You want to ask an artificial intelligence about them, but everything is spread across a web site.

1. **🔑 Sign in.** A browser opens and you sign in with your account.
2. **📥 Save.** The program visits the pages of the course and copies them to your computer.
3. **🎧 Transcribe.** It turns what is said in the videos into text.
4. **📚 Study.** You get a folder sorted by module, with a guide in Spanish and the origin of each part.

The program does not get around sign-ins or payments, and it does not start labs or graded quizzes. What it cannot read it marks as incomplete.

## Words you will find

| Word | What it means |
| --- | --- |
| Learning path | An ordered list of courses on Google Skills. |
| Transcript | The text of what is said in a video. |
| Certification | An exam that gives a title about a subject. |
| Terminal | The window where you give orders with text. |

## Quick start

You need Windows, [Git](https://git-scm.com/downloads), [Python](https://www.python.org/downloads/) 3.11 or later and a Google Skills account with access to the course. Type this in a terminal:

```powershell
git clone https://github.com/SVN11X/google_skills_pde_extractor
cd google_skills_pde_extractor
scripts\run_windows.bat list-certs
scripts\run_windows.bat all --cert pde
```

The first time, the needed parts are installed. `list-certs` shows the registered certifications:

```text
pde	Professional Data Engineer Certification	https://www.skills.google/paths/16	certifications/pde_path_16
pcd	Professional Cloud Developer Certification	https://partner.skills.google/paths/82	certifications/pcd_path_82
```

The last order runs everything. It opens the browser so you can sign in and then press ENTER in the terminal. It can take a long time. The result is in `certifications/pde_path_16`.

## One step further: what happens inside

![The program opens the course with your account, turns the audio into text, checks what is missing and sorts everything by module.](docs/images/how-it-works.en.svg)

The program opens the course with your account, turns the audio into text on your computer, checks what is missing and sorts everything by module. If it is interrupted, running it again keeps what it already saved.

The repository also includes `lab_guide`, a Windows application that goes with you step by step through a lab you do by hand.

## Go deeper

| If you want to | Read |
| --- | --- |
| See every order, the folders and the care with data | [Reference](docs/reference.md) |
| Understand each stage | [How it works](docs/how-it-works.md) |
| Be guided through a lab | [lab_guide](lab_guide/README.md) |
| See an example of the result | [Example](output_example/README.md) |

## Contributing

Open an [issue](https://github.com/SVN11X/google_skills_pde_extractor/issues), a public note to report a problem or propose a change, before you start.

## License

The code uses the [MIT](LICENSE) license, which allows using and changing it. The course material belongs to its owners and is not in this repository.
