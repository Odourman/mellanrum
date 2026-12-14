#!/bin/bash
R=$(cd "$(dirname "$0")" && pwd)
export ATARI_KIT="$R/kit/kit" ORACLE="$R/prior/ci" PASSWORD_TABLE="$R/prior/ci/inputs/password_table.json"
xvfb-run -a -s '-screen 0 1280x900x24' python "$R/Bplus/route/route10.py" stella
