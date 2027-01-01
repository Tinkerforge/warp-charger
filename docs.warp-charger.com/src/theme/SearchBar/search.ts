export type Page = {
  url: string;
  path: string;
  rank: number;
  sections: [anchor: string, heading: string, text: string, hardwareTypes?: string[]][];
};

export type Section = {
  page: Page;
  title: string;
  anchor: string;
  heading: string;
  text: string;
  hardwareTypes?: string[];
};

export type SearchResult = {
  sections: Section[];
  words: string[];
  corrected: boolean;
  partial: boolean;
};

const MAX_PER_PAGE = 3;
// Shorter results are filled up with sections that contain only some of the words
const MIN_RESULTS = 5;
const FILLERS = new Set((
  'als am an auf aus bei bin das dem den der des die ein eine einem einen einer es für ich im in ist kann man mein meine '
  + 'meinem meinen meiner mich mir mit oder und vom von was welche welcher welches wenn wie wo zu zum zur '
  + 'a an and are at by can do does for from how i if is it my of on or the to what when where which with'
).split(' '));
const UMLAUTS: [RegExp, string][] = [
  [/ä|ae/g, '(?:ä|ae)'],
  [/ö|oe/g, '(?:ö|oe)'],
  [/ü|ue/g, '(?:ü|ue)'],
  [/ß|ss/g, '(?:ß|ss)'],
];

export function getSections(pages: Page[]): Section[] {
  return pages.flatMap((page) =>
    page.sections.map(([anchor, heading, text, hardwareTypes]) =>
      ({page, title: page.sections[0][1], anchor, heading, text, hardwareTypes})));
}

function toPattern(word: string): string {
  return UMLAUTS.reduce(
    (pattern, [umlaut, replacement]) => pattern.replace(umlaut, replacement),
    word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'),
  );
}

export function getWords(query: string): string[] {
  const words = query.toLowerCase().split(/\s+/)
    .map((word) => word.replace(/^["'„“”(]+|["'“”).,:;?!]+$/g, ''))
    .filter(Boolean);
  const relevant = words.filter((word) => !FILLERS.has(word));
  return [...new Set(relevant.length ? relevant : words)];
}

// Lower is better, null if the section does not contain the word
function scoreWord(section: Section, {any, start, whole}: Record<'any' | 'start' | 'whole', RegExp>): number | null {
  if (any.test(section.heading)) {
    return whole.test(section.heading) ? 0 : start.test(section.heading) ? 2 : 5;
  }
  const inPage = any.test(section.title) || any.test(section.page.path);
  if (any.test(section.text)) {
    return inPage ? 10 : start.test(section.text) ? 25 : 32;
  }
  return inPage ? 20 : null;
}

const getFolder = (url: string) => url.replace(/[^/]*\/?$/, '');

function rankSections(sections: Section[], words: string[], url: string) {
  const folder = getFolder(url);
  const patterns = words.map((word) => {
    const pattern = toPattern(word);
    return {
      any: new RegExp(pattern, 'iu'),
      start: new RegExp(`(?<![\\p{L}\\p{N}])${pattern}`, 'iu'),
      whole: new RegExp(`(?<![\\p{L}\\p{N}])${pattern}(?![\\p{L}\\p{N}])`, 'iu'),
    };
  });
  const phrase = words.length > 1 ? new RegExp(words.map(toPattern).join('[\\s-]+'), 'iu') : null;
  const found = words.map(() => false);
  let matches: {section: Section; score: number; count: number}[] = [];

  for (const section of sections) {
    const scores = patterns.map((pattern) => scoreWord(section, pattern));
    scores.forEach((score, i) => { found[i] ||= score !== null; });
    const matched = scores.filter((score) => score !== null);
    // The page title matches for all sections of the page, only list the page itself then
    if (!matched.length || (section.anchor && matched.every((score) => score === 20))) {
      continue;
    }
    let score = matched.reduce((sum, value) => sum + value, 0) + Math.min(section.heading.length, 60) / 10;
    if (phrase?.test(section.heading)) score -= 10;
    else if (phrase?.test(section.text)) score -= 8;
    if (!section.anchor) score -= 4;
    if (getFolder(section.page.url) !== folder) score += section.page.rank;
    matches.push({section, score, count: matched.length});
  }

  const count = Math.max(0, ...matches.map((match) => match.count));
  matches.sort((a, b) => b.count - a.count || a.score - b.score);
  const best = matches.filter((match) => match.count === count);
  matches = best.length < MIN_RESULTS ? matches.slice(0, MIN_RESULTS) : best;

  const perPage = new Map<Page, number>();
  const first: Section[] = [];
  const rest: Section[] = [];
  for (const {section} of matches) {
    const n = (perPage.get(section.page) ?? 0) + 1;
    perPage.set(section.page, n);
    (n <= MAX_PER_PAGE ? first : rest).push(section);
  }
  return {sections: [...first, ...rest], found, partial: count < words.length};
}

function getDistance(a: string, b: string, max: number): number {
  let previous = Array.from({length: b.length + 1}, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const row = [i];
    for (let j = 1; j <= b.length; j++) {
      row[j] = Math.min(previous[j] + 1, row[j - 1] + 1, previous[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    }
    if (Math.min(...row) > max) {
      return max + 1;
    }
    previous = row;
  }
  return previous[b.length];
}

const vocabularies = new WeakMap<Section[], Map<string, number>>();

function getVocabulary(sections: Section[]): Map<string, number> {
  let vocabulary = vocabularies.get(sections);
  if (!vocabulary) {
    vocabulary = new Map();
    for (const section of sections) {
      for (const word of `${section.heading} ${section.text}`.toLowerCase().match(/\p{L}{4,}/gu) ?? []) {
        vocabulary.set(word, (vocabulary.get(word) ?? 0) + 1);
      }
    }
    vocabularies.set(sections, vocabulary);
  }
  return vocabulary;
}

function correct(word: string, sections: Section[]): string {
  if (word.length < 4) {
    return word;
  }
  const max = word.length < 8 ? 1 : 2;
  let best = {word, distance: max + 1, count: 0};
  for (const [candidate, count] of getVocabulary(sections)) {
    if (candidate[0] !== word[0] || Math.abs(candidate.length - word.length) > max) {
      continue;
    }
    const distance = getDistance(word, candidate, max);
    if (distance < best.distance || (distance === best.distance && distance <= max && count > best.count)) {
      best = {word: candidate, distance, count};
    }
  }
  return best.word;
}

/** `url` is the current page: Its device and the API reference are only ranked lower for readers of other pages */
export function search(sections: Section[], query: string, url: string): SearchResult {
  const words = getWords(query);
  if (!words.length) {
    return {sections: [], words, corrected: false, partial: false};
  }
  const result = rankSections(sections, words, url);
  const correctedWords = words.map((word, i) => (result.found[i] ? word : correct(word, sections)));
  if (correctedWords.some((word, i) => word !== words[i])) {
    const correctedResult = rankSections(sections, correctedWords, url);
    if (!correctedResult.partial) {
      return {sections: correctedResult.sections, words: correctedWords, corrected: true, partial: false};
    }
  }
  return {sections: result.sections, words, corrected: false, partial: result.partial};
}

export type TextPart = {text: string; marked: boolean};

export function markWords(text: string, words: string[]): TextPart[] {
  if (!words.length) {
    return [{text, marked: false}];
  }
  const pattern = new RegExp(`(${[...words].sort((a, b) => b.length - a.length).map(toPattern).join('|')})`, 'iu');
  return text.split(pattern).map((part, i) => ({text: part, marked: i % 2 === 1})).filter((part) => part.text);
}

/** The part of the text with the most of the words */
export function getExcerpt(text: string, words: string[], length = 150): string {
  const positions = words.flatMap((word) =>
    [...text.matchAll(new RegExp(toPattern(word), 'giu'))].slice(0, 50).map((match) => ({word, index: match.index})))
    .sort((a, b) => a.index - b.index);
  let best = {index: 0, count: 0};
  for (const {index} of positions) {
    const count = new Set(
      positions.filter((p) => p.index >= index && p.index < index + length - 40).map((p) => p.word)).size;
    if (count > best.count) {
      best = {index, count};
    }
  }
  let start = Math.max(0, best.index - 40);
  if (start > 0) {
    start = text.indexOf(' ', start) + 1;
    if (start === 0 || start > best.index) {
      start = best.index;
    }
  }
  let end = Math.min(text.length, start + length);
  if (end < text.length) {
    end = Math.max(text.lastIndexOf(' ', end), start + length - 40);
  }
  return `${start > 0 ? '… ' : ''}${text.slice(start, end)}${end < text.length ? ' …' : ''}`;
}
