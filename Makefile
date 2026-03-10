run:
	python3 homework.py
	mv simu* report/figures
	cd report && $(MAKE) report-in

watch:
	cd report && latexmk -pdf -pvc main.tex