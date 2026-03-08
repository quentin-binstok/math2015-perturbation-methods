run:
	python3 homework.py
	mv simu* report/figures
	typst c report/main.typ report.pdf