# Records the integrity check and the README check. Run from the repository root: vhs docs/demo/verify-light.tape
Output docs/demo/verify-light.gif
Set Shell "bash"
Set FontSize 14
Set Width 1200
Set Height 400
Set Padding 20
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Type "set -o pipefail" Enter
Type "clear" Enter
Show
Type "python3 -I make_provenance.py --verify" Sleep 500ms Enter
Sleep 2s
Type "python3 -m unittest discover -s tests_readme 2>&1 | tail -4" Sleep 500ms Enter
Sleep 4s
