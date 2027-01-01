const fs = require('fs');
const path = require('path');
const {parse} = require('parse5');

const INDEX_DIR = 'search-index';
const API_REFERENCE = '/docs/interfaces/mqtt_http/api_reference/';
const DEVICE = /\/docs\/(warp\d|wem\d|warp\d_stand|warp_ladesäule)\//;
const HARDWARE_TYPE = /^(.+)_(warp\d|wem\d?|any)$/;
const INLINE = new Set(['a', 'b', 'code', 'em', 'i', 'kbd', 'mark', 'small', 'span', 'strong', 'sub', 'sup']);
const SKIPPED = new Set(['button', 'noscript', 'script', 'style', 'svg']);

const attr = (node, name) => node.attrs?.find((a) => a.name === name)?.value ?? '';
const hasClass = (node, name) => attr(node, 'class').split(/\s+/).some((c) => c === name || c.startsWith(`${name}_`));
const clean = (text) => text.replace(/[\u200b\u00ad]/g, '').replace(/\s+/g, ' ').trim();

function find(node, test) {
  if (test(node)) {
    return node;
  }
  for (const child of node.childNodes ?? []) {
    const found = find(child, test);
    if (found) {
      return found;
    }
  }
  return null;
}

const getBadges = (node) => find(node, (n) => hasClass(n, 'badges'));

function getText(node) {
  if (node.nodeName === '#text') {
    return node.value;
  }
  if (SKIPPED.has(node.nodeName) || hasClass(node, 'hash-link') || attr(node, 'role') === 'tablist') {
    return '';
  }
  if (hasClass(node, 'theme-admonition') && getBadges(node)) {
    return ''; // List of the supported devices, see getSections
  }
  const text = (node.childNodes ?? []).map(getText).join('');
  if (hasClass(node, 'admonitionHeading') && !clean(text).includes(' ')) {
    return ''; // Only a label such as "Hinweis"
  }
  const isInline = INLINE.has(node.nodeName) && !hasClass(node, 'token-line') && !hasClass(node, 'badge');
  return isInline ? text : ` ${text} `;
}

function getSections(content, isApi) {
  const sections = [{anchor: '', heading: '', text: ''}];
  const visit = (node) => {
    if (/^h[1-4]$/.test(node.nodeName)) {
      const id = attr(node, 'id');
      const heading = clean(getText(node));
      if (node.nodeName === 'h1') {
        sections[0].heading = heading;
        return;
      }
      if (id && (!isApi || HARDWARE_TYPE.test(id))) {
        sections.push({anchor: id, heading, text: ''});
        return;
      }
    }
    if (find(node, (n) => /^h[1-4]$/.test(n.nodeName))) {
      node.childNodes.forEach(visit);
    } else {
      sections.at(-1).text += `${getText(node)} `;
    }
  };
  visit(content);
  // At the end of the text, so that excerpts don't start with it
  const badges = getBadges(content);
  if (badges) {
    sections[0].text += getText(badges);
  }
  return sections.map((section) => ({...section, text: clean(section.text)}));
}

// The API reference has each function once per hardware type, in hidden tabs.
function mergeHardwareTypes(sections, current) {
  const merged = new Map();
  for (const section of sections) {
    const [, anchor, type] = section.anchor.match(HARDWARE_TYPE) ?? [null, section.anchor, null];
    const entry = merged.get(anchor) ?? {...section, anchor, types: []};
    if (type) {
      entry.types.push(type);
    }
    if (section.text.length > entry.text.length) {
      entry.text = section.text;
    }
    merged.set(anchor, entry);
  }
  const order = (type) => (current.includes(type) ? current.indexOf(type) : type === 'any' ? 200 : 100);
  return [...merged.values()].map((entry) => ({
    ...entry,
    types: entry.types.sort((a, b) => order(a) - order(b) || b.localeCompare(a)),
  }));
}

function getPage(html, url, current) {
  const document = parse(html);
  const content = find(document, (node) => hasClass(node, 'theme-doc-markdown'));
  if (!content) {
    return null; // Redirect
  }
  const isApi = url.includes(API_REFERENCE);
  const device = url.match(DEVICE)?.[1];
  const breadcrumbs = find(document, (node) => hasClass(node, 'theme-doc-breadcrumbs'));
  const items = breadcrumbs ? find(breadcrumbs, (node) => node.nodeName === 'ul').childNodes : [];
  let sections = getSections(content, isApi);
  if (isApi) {
    sections = mergeHardwareTypes(sections, current);
  }
  return {
    url,
    path: items.slice(0, -1).map((item) => clean(getText(item))).join(' › '),
    rank: isApi ? 15 : device && !current.includes(device) ? 10 : 0,
    sections: sections.map(({anchor, heading, text, types}) => [anchor, heading, text, ...(types?.length ? [types] : [])]),
  };
}

/**
 * Writes the index for the search (src/theme/SearchBar) to
 * <baseUrl>/search-index/pages.json after the build of each language.
 *
 * `current` are the current device generations: In the search results the
 * other ones are listed below them. "npm run start" uses the index of the
 * last build.
 */
module.exports = function searchIndex(context, {current}) {
  return {
    name: 'search-index',

    configureWebpack() {
      return {
        devServer: {
          static: [{directory: path.join(context.outDir, INDEX_DIR), publicPath: `${context.baseUrl}${INDEX_DIR}`, watch: false}],
        },
      };
    },

    async postBuild({outDir, baseUrl}) {
      const files = fs.readdirSync(path.join(outDir, 'docs'), {recursive: true})
        .filter((file) => path.basename(file) === 'index.html')
        .sort();
      const pages = files
        .map((file) => getPage(
          fs.readFileSync(path.join(outDir, 'docs', file), 'utf8'),
          `${baseUrl}docs/${path.dirname(file).split(path.sep).join('/')}`,
          current,
        ))
        .filter(Boolean);
      const untitled = pages.filter((page) => !page.sections[0][1]);
      if (!pages.length || untitled.length) {
        throw new Error(`Search index: No pages or pages without title: ${untitled.map((page) => page.url).join(', ')}`);
      }
      fs.mkdirSync(path.join(outDir, INDEX_DIR), {recursive: true});
      fs.writeFileSync(path.join(outDir, INDEX_DIR, 'pages.json'), JSON.stringify(pages));
    },
  };
};
