#!/bin/bash
# start a local server, run the given node script, stop the server
cd /tmp/claude-0/-home-claude/eaa34c0b-74e7-523d-8ecc-ea3ad3b4867b/scratchpad
python3 -m http.server 8765 >/dev/null 2>&1 & SV=$!; sleep 1
timeout 120 node "$@" 2>&1 | grep -v -E 'agent-proxy|fonts|cdnjs|Allowed|^If a|^Use the|^- '
kill $SV
