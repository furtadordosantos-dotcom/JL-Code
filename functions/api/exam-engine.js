// Motor da nova prova final: sorteio balanceado, embaralhamento e correção
// no servidor. Gabaritos nunca saem daqui antes do envio da tentativa.
import { examBank, examChallenges } from './exam-catalog.js';

export const EXAM_THEORY_COUNT = 40;
export const EXAM_DURATION_MS = 90 * 60 * 1000;
export const EXAM_GRACE_MS = 5 * 60 * 1000;
export const THEORY_WEIGHT = 0.7;
export const PRACTICE_WEIGHT = 0.3;
export const PASS_PERCENT = 80;

const byId = new Map(examBank.map((q) => [q.id, q]));
const challengeById = new Map(examChallenges.map((c) => [c.id, c]));
export const questionById = (id) => byId.get(id);
export const challengeByIdFn = (id) => challengeById.get(id);

function shuffle(list, random = Math.random) {
  const arr = [...list];
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

// 40 questões: 14/13/13 por tecnologia (a que recebe 14 gira por sorteio),
// níveis proporcionais ao banco (intermediário/avançado/profissional).
export function drawQuestions(random = Math.random) {
  const techs = shuffle(['html', 'css', 'javascript'], random);
  const counts = { [techs[0]]: 14, [techs[1]]: 13, [techs[2]]: 13 };
  const levelPlan = {
    14: { intermediario: 5, avancado: 6, profissional: 3 },
    13: { intermediario: 5, avancado: 5, profissional: 3 }
  };
  const drawn = [];
  for (const tech of ['html', 'css', 'javascript']) {
    const plan = levelPlan[counts[tech]];
    for (const [level, amount] of Object.entries(plan)) {
      const pool = examBank.filter((q) => q.tech === tech && q.level === level);
      drawn.push(...shuffle(pool, random).slice(0, amount));
    }
  }
  return shuffle(drawn, random).map((q) => ({
    id: q.id,
    optionOrder: shuffle([0, 1, 2, 3], random)
  }));
}

export function drawChallenges(random = Math.random) {
  return ['html', 'css', 'javascript'].map((tech) => {
    const pool = examChallenges.filter((c) => c.tech === tech);
    return pool[Math.floor(random() * pool.length)].id;
  });
}

// Versão pública: sem gabarito, sem explicação, sem padrões de correção.
export function publicSession(session) {
  return {
    id: session.id,
    startedAt: session.started_at,
    expiresAt: session.expires_at,
    durationMinutes: 90,
    theoryWeight: 70,
    practiceWeight: 30,
    passPercent: PASS_PERCENT,
    questions: JSON.parse(session.questions_json).map((entry, index) => {
      const q = byId.get(entry.id);
      return {
        index,
        id: q.id,
        tech: q.tech,
        level: q.level,
        topic: q.topic,
        prompt: q.prompt,
        code: q.code || null,
        options: entry.optionOrder.map((original) => q.options[original])
      };
    }),
    challenges: JSON.parse(session.challenges_json).map((id) => {
      const c = challengeById.get(id);
      return {
        id: c.id,
        tech: c.tech,
        title: c.title,
        prompt: c.prompt,
        starter: c.starter,
        criteria: c.criteria.map((item) => item.label)
      };
    }),
    draft: {
      answers: JSON.parse(session.answers_json || '{}'),
      code: JSON.parse(session.code_json || '{}')
    }
  };
}

export function gradeTheory(session, answers) {
  const entries = JSON.parse(session.questions_json);
  let correct = 0;
  const byTech = {};
  const missedTopics = [];
  entries.forEach((entry, index) => {
    const q = byId.get(entry.id);
    byTech[q.tech] = byTech[q.tech] || { total: 0, correct: 0 };
    byTech[q.tech].total += 1;
    const selectedDisplay = answers ? answers[index] : null;
    const selectedOriginal =
      selectedDisplay === null || selectedDisplay === undefined
        ? null
        : entry.optionOrder[Number(selectedDisplay)];
    if (selectedOriginal === q.correct) {
      correct += 1;
      byTech[q.tech].correct += 1;
    } else {
      missedTopics.push({ tech: q.tech, topic: q.topic, review: q.review });
    }
  });
  for (const tech of Object.keys(byTech)) {
    const item = byTech[tech];
    item.percent = Math.round((item.correct / item.total) * 100);
  }
  return {
    correct,
    total: entries.length,
    percent: Math.round((correct / entries.length) * 1000) / 10,
    byTech,
    missedTopics
  };
}

// Correção prática no servidor por critérios estruturais verificáveis
// (padrões ficam só no servidor; o aluno vê apenas os rótulos).
export function gradePractice(session, codeByChallenge) {
  const ids = JSON.parse(session.challenges_json);
  let passedCriteria = 0;
  let totalCriteria = 0;
  const details = ids.map((id) => {
    const challenge = challengeById.get(id);
    const code = String((codeByChallenge && codeByChallenge[id]) || '').slice(0, 20000);
    const criteria = challenge.criteria.map((item) => {
      const passed = new RegExp(item.pattern, 'i').test(code);
      totalCriteria += 1;
      if (passed) passedCriteria += 1;
      return { label: item.label, passed };
    });
    return { id, tech: challenge.tech, title: challenge.title, criteria };
  });
  return {
    passedCriteria,
    totalCriteria,
    percent: totalCriteria ? Math.round((passedCriteria / totalCriteria) * 1000) / 10 : 0,
    details
  };
}

export function finalScore(theoryPercent, practicePercent) {
  return Math.round((theoryPercent * THEORY_WEIGHT + practicePercent * PRACTICE_WEIGHT) * 10) / 10;
}
