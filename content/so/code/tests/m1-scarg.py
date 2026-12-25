from harness import *
out, _ = run()
check(out == 'structura are 16 octeti, buf incepe la 8\nle: fd = 5, buf = foo\nbe: fd = 0 (gresit pe o masina little-endian)\n', 'ieșirea', out); ok('SCARG alege jumătatea bună a locului')
