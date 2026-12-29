/**
 * @file quiet.cpp
 * @author Adriweb
 * @brief TinySTL calls operator new, and v16’s allocation-failure handler pulls
 *        in vfprintf and nanoprintf. Overriding just that handler brought the
 *        size down to 7113 bytes (originally 7303, was bugged at 11829). 
 * @date 2026-12-29
 */

// Use the CE boot formatter for libc++ failures, even in release builds.
#undef NDEBUG
#include <debug.h>
#include <ti/sprintf.h>
#include <__verbose_abort>
#include <cstdarg>
#include <cstdlib>

void std::__libcpp_verbose_abort(const char* format, ...) noexcept {
    va_list args;
    va_start(args, format);
    boot_vsprintf(dbgerr, format, args);
    va_end(args);
    std::abort();
}