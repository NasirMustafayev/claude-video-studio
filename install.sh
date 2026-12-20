#!/bin/sh
# Claude Video Studio — bir dəfəlik quraşdırma. Təkrar işlətmək təhlükəsizdir.
#   sh install.sh          agentləri və skill-ləri quraşdır, alətləri yoxla
#   sh install.sh --yes    style-copy alətlərini də yüklə (bir neçə GB)
set -eu
cd "$(dirname "$0")"

echo "1/4  Agentlər → .claude/agents/"
mkdir -p .claude/agents .claude/skills
cp agents/*.md .claude/agents/

echo "2/4  Skill-lər → .claude/skills/"
for s in skills/*/; do
  name=$(basename "$s")
  rm -rf ".claude/skills/$name"
  cp -R "$s" ".claude/skills/$name"
done

echo "3/4  İş qovluqları"
mkdir -p input references research plan review output work assets/music assets/fonts
[ -f plan/decisions.md ] || touch plan/decisions.md

echo "4/4  Alətlər"
sh setup.sh || echo "   (setup.sh xəta verdi — style-copy öz alətlərini yükləyə bilər, davam edirik)"
if [ "${1:-}" = "--yes" ]; then
  sh .claude/skills/style-copy/scripts/bootstrap.sh --yes
else
  sh .claude/skills/style-copy/scripts/bootstrap.sh --check || true
  echo "   Çatışan alətləri yükləmək üçün:  sh install.sh --yes"
fi

echo
echo "Hazırdır. İndi 'claude' yazın və '/agents' ilə 4 agenti yoxlayın."
