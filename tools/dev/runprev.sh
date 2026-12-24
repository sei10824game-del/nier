#!/bin/bash
# Usage: runprev.sh "ids=a,b;views=35,215;skills=0;skill=20,21;frames=0.3,0.55;dist=1;pitch=12;time=4000"  -> run/preview/*.png
cd "$(dirname "$0")/../.."; J=$(ls -d /opt/jdk17 /tmp/jdk/jdk-17* 2>/dev/null | head -1); export JAVA_HOME=${J:-$JAVA_HOME}
rm -rf run/preview run/saves/preview && mkdir -p run/saves && cp -r run/world run/saves/preview && rm -rf run/saves/preview/playerdata run/saves/preview/entities
export ALSOFT_DRIVERS=null   # real sound engine without a device
timeout ${T:-1700} xvfb-run -a -s "-screen 0 1280x1024x24" ./gradlew runClient -Ppreview=1 "-PpreviewArgs=$1" --no-daemon --offline > /tmp/cli.log 2>&1
grep -E "PREVIEW|Caused by|FATAL|error:|SKILL ERR" /tmp/cli.log | sort | uniq -c | head -8 | cut -c1-220; ls run/preview | wc -l
