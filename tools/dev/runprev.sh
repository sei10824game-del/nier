#!/bin/bash
cd /home/user/nier; export JAVA_HOME=${JAVA_HOME:-/opt/jdk17}
rm -rf run/preview run/saves/preview && mkdir -p run/saves && cp -r run/world run/saves/preview && rm -rf run/saves/preview/playerdata run/saves/preview/entities
timeout 1100 xvfb-run -a -s "-screen 0 1280x800x24" ./gradlew runClient -Ppreview=1 -PpreviewSkills=${2:-1} -PpreviewIds="$1" -PpreviewDist=${3:-1} --no-daemon > /tmp/cli.log 2>&1
grep -E "PREVIEW|Caused by|FATAL" /tmp/cli.log | head -5 | cut -c1-200; ls run/preview | wc -l
