let breathingIntervalId = null;
let breathingPhaseIndex = 0;
const breathingPhases = [
  { label: 'Inhale', durationMs: 4000 },
  { label: 'Hold', durationMs: 4000 },
  { label: 'Exhale', durationMs: 4000 },
  { label: 'Hold', durationMs: 4000 },
];

function setInstruction(text){
  const el = document.querySelector('#breath .instruction');
  if (el) el.textContent = text;
}

function setPlaying(isPlaying){
  const el = document.getElementById('breath');
  if (!el) return;
  if (isPlaying) el.classList.add('play');
  else el.classList.remove('play');
}

function nextPhase(){
  breathingPhaseIndex = (breathingPhaseIndex + 1) % breathingPhases.length;
  const phase = breathingPhases[breathingPhaseIndex];
  setInstruction(phase.label);
  setPlaying(phase.label !== 'Hold');
}

function startBreathing(){
  stopBreathing();
  breathingPhaseIndex = -1;
  nextPhase();
  breathingIntervalId = setInterval(nextPhase, breathingPhases[0].durationMs);
}

function stopBreathing(){
  if (breathingIntervalId){
    clearInterval(breathingIntervalId);
    breathingIntervalId = null;
  }
  setInstruction('Press start');
  setPlaying(false);
}

window.startBreathing = startBreathing;
window.stopBreathing = stopBreathing;

