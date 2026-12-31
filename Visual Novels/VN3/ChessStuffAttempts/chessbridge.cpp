// ChessBridge: minimal Windows x64 process/pipe bridge for GameMaker <-> Stockfish UCI.
// Build as chessbridge_x64.dll. This DLL only launches the explicitly supplied Stockfish
// executable and forwards text through its standard input/output pipes.

#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <string>
#include <vector>
#include <algorithm>

static HANDLE g_process = nullptr;
static HANDLE g_child_stdin_write = nullptr;
static HANDLE g_child_stdout_read = nullptr;
static std::string g_poll_output;
static std::string g_last_error;

static std::wstring utf8_to_wide(const char* value)
{
    if (!value || !*value) return std::wstring();
    int count = MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, value, -1, nullptr, 0);
    UINT code_page = CP_UTF8;
    DWORD flags = MB_ERR_INVALID_CHARS;
    if (count <= 0)
    {
        code_page = CP_ACP;
        flags = 0;
        count = MultiByteToWideChar(code_page, flags, value, -1, nullptr, 0);
    }
    if (count <= 0) return std::wstring();
    std::vector<wchar_t> buffer(static_cast<size_t>(count));
    if (MultiByteToWideChar(code_page, flags, value, -1, buffer.data(), count) <= 0)
        return std::wstring();
    return std::wstring(buffer.data());
}

static std::string wide_to_utf8(const wchar_t* value)
{
    if (!value || !*value) return std::string();
    int count = WideCharToMultiByte(CP_UTF8, 0, value, -1, nullptr, 0, nullptr, nullptr);
    if (count <= 0) return std::string();
    std::vector<char> buffer(static_cast<size_t>(count));
    if (WideCharToMultiByte(CP_UTF8, 0, value, -1, buffer.data(), count, nullptr, nullptr) <= 0)
        return std::string();
    return std::string(buffer.data());
}

static void set_error(const std::string& message)
{
    g_last_error = message;
}

static void set_win_error(const char* operation, DWORD code)
{
    wchar_t* message = nullptr;
    FormatMessageW(
        FORMAT_MESSAGE_ALLOCATE_BUFFER | FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS,
        nullptr, code, MAKELANGID(LANG_NEUTRAL, SUBLANG_DEFAULT),
        reinterpret_cast<LPWSTR>(&message), 0, nullptr);

    std::string detail = message ? wide_to_utf8(message) : std::string("Windows error ") + std::to_string(code);
    if (message) LocalFree(message);
    g_last_error = std::string(operation) + ": " + detail;
}

static void close_handle(HANDLE& handle)
{
    if (handle && handle != INVALID_HANDLE_VALUE)
    {
        CloseHandle(handle);
        handle = nullptr;
    }
}

static bool write_raw(const char* data, DWORD length)
{
    if (!g_child_stdin_write) return false;
    DWORD offset = 0;
    while (offset < length)
    {
        DWORD written = 0;
        if (!WriteFile(g_child_stdin_write, data + offset, length - offset, &written, nullptr) || written == 0)
        {
            set_win_error("WriteFile to Stockfish failed", GetLastError());
            return false;
        }
        offset += written;
    }
    return true;
}

static void stop_internal()
{
    if (g_child_stdin_write)
    {
        const char quit_line[] = "quit\n";
        DWORD ignored = 0;
        WriteFile(g_child_stdin_write, quit_line, static_cast<DWORD>(sizeof(quit_line) - 1), &ignored, nullptr);
    }

    if (g_process)
    {
        DWORD wait_result = WaitForSingleObject(g_process, 1800);
        if (wait_result == WAIT_TIMEOUT)
        {
            TerminateProcess(g_process, 1);
            WaitForSingleObject(g_process, 1000);
        }
    }

    close_handle(g_child_stdin_write);
    close_handle(g_child_stdout_read);
    close_handle(g_process);
    g_poll_output.clear();
}

extern "C" __declspec(dllexport) double __cdecl ChessBridge_Start(const char* executable_path_utf8)
{
    stop_internal();
    g_last_error.clear();

    std::wstring executable_path = utf8_to_wide(executable_path_utf8);
    if (executable_path.empty())
    {
        set_error("Stockfish executable path was empty or could not be decoded as UTF-8.");
        return 0.0;
    }

    DWORD attributes = GetFileAttributesW(executable_path.c_str());
    if (attributes == INVALID_FILE_ATTRIBUTES || (attributes & FILE_ATTRIBUTE_DIRECTORY))
    {
        set_error("Stockfish executable was not found at: " + std::string(executable_path_utf8 ? executable_path_utf8 : "(null)"));
        return 0.0;
    }

    // Resolve a full path so CreateProcess and the Stockfish NNUE working directory are stable.
    std::vector<wchar_t> full_buffer(32768);
    DWORD full_length = GetFullPathNameW(executable_path.c_str(), static_cast<DWORD>(full_buffer.size()), full_buffer.data(), nullptr);
    if (full_length == 0 || full_length >= full_buffer.size())
    {
        set_win_error("GetFullPathNameW failed", GetLastError());
        return 0.0;
    }
    std::wstring full_path(full_buffer.data());

    size_t slash = full_path.find_last_of(L"\\/");
    std::wstring working_folder = (slash == std::wstring::npos) ? std::wstring() : full_path.substr(0, slash);

    SECURITY_ATTRIBUTES security{};
    security.nLength = sizeof(SECURITY_ATTRIBUTES);
    security.bInheritHandle = TRUE;
    security.lpSecurityDescriptor = nullptr;

    HANDLE child_stdout_read = nullptr;
    HANDLE child_stdout_write = nullptr;
    HANDLE child_stdin_read = nullptr;
    HANDLE child_stdin_write = nullptr;

    if (!CreatePipe(&child_stdout_read, &child_stdout_write, &security, 0))
    {
        set_win_error("Could not create Stockfish stdout pipe", GetLastError());
        return 0.0;
    }
    if (!SetHandleInformation(child_stdout_read, HANDLE_FLAG_INHERIT, 0))
    {
        set_win_error("Could not configure Stockfish stdout pipe", GetLastError());
        close_handle(child_stdout_read); close_handle(child_stdout_write);
        return 0.0;
    }

    if (!CreatePipe(&child_stdin_read, &child_stdin_write, &security, 0))
    {
        set_win_error("Could not create Stockfish stdin pipe", GetLastError());
        close_handle(child_stdout_read); close_handle(child_stdout_write);
        return 0.0;
    }
    if (!SetHandleInformation(child_stdin_write, HANDLE_FLAG_INHERIT, 0))
    {
        set_win_error("Could not configure Stockfish stdin pipe", GetLastError());
        close_handle(child_stdout_read); close_handle(child_stdout_write);
        close_handle(child_stdin_read); close_handle(child_stdin_write);
        return 0.0;
    }

    STARTUPINFOW startup{};
    startup.cb = sizeof(STARTUPINFOW);
    startup.dwFlags = STARTF_USESTDHANDLES | STARTF_USESHOWWINDOW;
    startup.wShowWindow = SW_HIDE;
    startup.hStdInput = child_stdin_read;
    startup.hStdOutput = child_stdout_write;
    startup.hStdError = child_stdout_write;

    PROCESS_INFORMATION process_info{};
    std::wstring command_line = L"\"" + full_path + L"\"";
    std::vector<wchar_t> mutable_command(command_line.begin(), command_line.end());
    mutable_command.push_back(L'\0');

    BOOL created = CreateProcessW(
        full_path.c_str(), mutable_command.data(), nullptr, nullptr, TRUE,
        CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP, nullptr,
        working_folder.empty() ? nullptr : working_folder.c_str(),
        &startup, &process_info);

    close_handle(child_stdin_read);
    close_handle(child_stdout_write);

    if (!created)
    {
        set_win_error("CreateProcessW could not launch Stockfish", GetLastError());
        close_handle(child_stdout_read);
        close_handle(child_stdin_write);
        return 0.0;
    }

    g_process = process_info.hProcess;
    close_handle(process_info.hThread);
    g_child_stdin_write = child_stdin_write;
    g_child_stdout_read = child_stdout_read;
    g_last_error.clear();
    return 1.0;
}

extern "C" __declspec(dllexport) double __cdecl ChessBridge_Send(const char* command_utf8)
{
    if (!command_utf8)
    {
        set_error("Cannot send a null UCI command.");
        return 0.0;
    }
    if (!g_process || !g_child_stdin_write)
    {
        set_error("Stockfish is not running.");
        return 0.0;
    }

    DWORD exit_code = 0;
    if (!GetExitCodeProcess(g_process, &exit_code) || exit_code != STILL_ACTIVE)
    {
        set_error("Stockfish process is no longer running.");
        return 0.0;
    }

    std::string line(command_utf8);
    while (!line.empty() && (line.back() == '\r' || line.back() == '\n')) line.pop_back();
    line += "\n";

    if (!write_raw(line.data(), static_cast<DWORD>(line.size()))) return 0.0;
    g_last_error.clear();
    return 1.0;
}

extern "C" __declspec(dllexport) const char* __cdecl ChessBridge_Poll()
{
    g_poll_output.clear();
    if (!g_child_stdout_read) return g_poll_output.c_str();

    // Non-blocking polling: never wait for Stockfish here; GameMaker calls this every Step.
    for (int pass = 0; pass < 64; ++pass)
    {
        DWORD available = 0;
        if (!PeekNamedPipe(g_child_stdout_read, nullptr, 0, nullptr, &available, nullptr))
        {
            DWORD error = GetLastError();
            if (error != ERROR_BROKEN_PIPE) set_win_error("PeekNamedPipe failed", error);
            break;
        }
        if (available == 0) break;

        char buffer[8192];
        DWORD to_read = (std::min)(available, static_cast<DWORD>(sizeof(buffer)));
        DWORD bytes_read = 0;
        if (!ReadFile(g_child_stdout_read, buffer, to_read, &bytes_read, nullptr) || bytes_read == 0)
        {
            DWORD error = GetLastError();
            if (error != ERROR_BROKEN_PIPE) set_win_error("ReadFile from Stockfish failed", error);
            break;
        }
        g_poll_output.append(buffer, buffer + bytes_read);
        if (g_poll_output.size() >= 512 * 1024) break;
    }

    return g_poll_output.c_str();
}

extern "C" __declspec(dllexport) double __cdecl ChessBridge_IsRunning()
{
    if (!g_process) return 0.0;
    DWORD exit_code = 0;
    if (!GetExitCodeProcess(g_process, &exit_code)) return 0.0;
    return (exit_code == STILL_ACTIVE) ? 1.0 : 0.0;
}

extern "C" __declspec(dllexport) double __cdecl ChessBridge_Stop()
{
    stop_internal();
    return 1.0;
}

extern "C" __declspec(dllexport) const char* __cdecl ChessBridge_LastError()
{
    return g_last_error.c_str();
}

extern "C" __declspec(dllexport) double __cdecl ChessBridge_LogicalProcessors()
{
    SYSTEM_INFO info{};
    GetSystemInfo(&info);
    return static_cast<double>(info.dwNumberOfProcessors == 0 ? 1 : info.dwNumberOfProcessors);
}

extern "C" __declspec(dllexport) const char* __cdecl ChessBridge_Version()
{
    return "ChessBridge 1.1.0 (Windows x64)";
}
