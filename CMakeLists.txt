cmake_minimum_required (VERSION 3.10)

if (POLICY CMP0141)
  cmake_policy(SET CMP0141 NEW)
  set(CMAKE_MSVC_DEBUG_INFORMATION_FORMAT "$<IF:$<AND:$<C_COMPILER_ID:MSVC>,$<CXX_COMPILER_ID:MSVC>>,$<$<CONFIG:Debug,RelWithDebInfo>:EditAndContinue>,$<$<CONFIG:Debug,RelWithDebInfo>:ProgramDatabase>>")
endif()

project ("Network monitor")

add_executable(network_monitor ping.cpp)

target_link_libraries(network_monitor PRIVATE iphlpapi ws2_32)

if (CMAKE_VERSION VERSION_GREATER 3.12)
  set_property(TARGET network_monitor PROPERTY CXX_STANDARD 20)
endif()

