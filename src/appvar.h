#pragma once

#include <stdint.h>

bool appvar_check();
const tinystl::string get_reply(const char *input);
bool isStopWord(tinystl::string &input);