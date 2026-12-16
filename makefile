# ----------------------------
# Makefile Options
# ----------------------------

NAME = Friend
DESCRIPTION = "The Companion - KYKY5435"
COMPRESSED = YES
COMPRESSED_MODE = zx7 #zx0 later
ARCHIVED = YES

CFLAGS = -Wall -Wextra -Oz
CXXFLAGS = -Wall -Wextra -Oz

DEPS = build_appvars

# ----------------------------

include $(shell cedev-config --makefile)

$(BINDIR):
	$(call MKDIR,$@)

build_appvars: $(BINDIR)
	python compiletextBIN.py
	convbin -i FDINPUT.bin  -o $(BINDIR)/FDINPUT.8xv  -j bin -k 8xv -n FDINPUT -r
	convbin -i FDOUTPUT.bin -o $(BINDIR)/FDOUTPUT.8xv -j bin -k 8xv -n FDOUTPUT -r
	convbin -i FDDICT.bin -o $(BINDIR)/FDDICT.8xv -j bin -k 8xv -n FDDICT -r
	convbin -i FDPOOLS.bin -o $(BINDIR)/FDPOOLS.8xv -j bin -k 8xv -n FDPOOLS -r