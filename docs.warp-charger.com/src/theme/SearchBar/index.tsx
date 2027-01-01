// Search dialog with the same look and keys as on www.tinkerforge.com and in
// the shops. The index is created by src/plugins/searchIndex.js and loaded
// when the dialog is opened for the first time.
import React, {type KeyboardEvent, type ReactNode, useEffect, useMemo, useRef, useState} from 'react';
import Link from '@docusaurus/Link';
import {useHistory, useLocation} from '@docusaurus/router';
import useBaseUrl from '@docusaurus/useBaseUrl';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import {getExcerpt, getSections, markWords, search, type Page, type Section} from './search';
import styles from './styles.module.css';

const LIMIT = 15;

const TEXT = {
  de: {
    button: 'Doku durchsuchen',
    placeholder: 'Zum Beispiel "Lastmanagement"',
    close: 'Schließen',
    empty: 'Suchbegriff eingeben.',
    loading: 'Suche wird geladen …',
    error: 'Die Suche konnte nicht geladen werden.',
    none: 'Keine Treffer für',
    corrected: 'Ergebnisse für',
    partial: 'Kein Abschnitt enthält alle Wörter. Die besten Treffer:',
    more: 'Treffer. Ein weiteres Wort grenzt die Suche ein.',
  },
  en: {
    button: 'Search the docs',
    placeholder: 'For example "load management"',
    close: 'Close',
    empty: 'Type a search term.',
    loading: 'Loading the search …',
    error: 'The search could not be loaded.',
    none: 'No results for',
    corrected: 'Results for',
    partial: 'No section contains all words. The best matches:',
    more: 'results. Add a word to narrow it down.',
  },
};

// Same key as used by the tabs with groupId="hardwareType"
function getUrl({page, anchor, hardwareTypes}: Section): string {
  if (!hardwareTypes) {
    return page.url + (anchor && `#${anchor}`);
  }
  const selected = localStorage.getItem('docusaurus.tab.hardwareType');
  const type = selected && hardwareTypes.includes(selected) ? selected : hardwareTypes[0];
  return `${page.url}?hardwareType=${type}#${anchor}_${type}`;
}

function SearchIcon({size}: {size: number}): ReactNode {
  return (
    <svg className={styles.icon} viewBox="0 0 20 20" width={size} height={size} aria-hidden="true">
      <circle cx="8.5" cy="8.5" r="5.75" />
      <path d="m13 13 5 5" />
    </svg>
  );
}

function Marked({text, words}: {text: string; words: string[]}): ReactNode {
  return markWords(text, words).map((part, i) => (part.marked ? <mark key={i}>{part.text}</mark> : part.text));
}

export default function SearchBar(): ReactNode {
  const {i18n} = useDocusaurusContext();
  const text = TEXT[i18n.currentLocale === 'de' ? 'de' : 'en'];
  const indexUrl = useBaseUrl('/search-index/pages.json');
  const history = useHistory();
  const {pathname} = useLocation();
  const dialog = useRef<HTMLDialogElement>(null);
  const input = useRef<HTMLInputElement>(null);
  const list = useRef<HTMLUListElement>(null);
  const loading = useRef(false);
  const [sections, setSections] = useState<Section[] | null>(null);
  const [failed, setFailed] = useState(false);
  const [query, setQuery] = useState('');
  const [selected, setSelected] = useState(0);

  const result = useMemo(
    () => (sections ? search(sections, query, decodeURI(pathname)) : null),
    [sections, query, pathname],
  );
  const shown = result?.sections.slice(0, LIMIT) ?? [];

  const load = () => {
    if (sections || loading.current) {
      return;
    }
    loading.current = true;
    setFailed(false);
    fetch(indexUrl, {cache: 'no-cache'})
      .then((response) => (response.ok ? response.json() : Promise.reject(new Error(String(response.status)))))
      .then((pages: Page[]) => setSections(getSections(pages)))
      .catch(() => setFailed(true))
      .finally(() => { loading.current = false; });
  };

  const open = () => {
    load();
    dialog.current?.showModal();
    input.current?.select();
  };

  const openRef = useRef(open);
  openRef.current = open;

  useEffect(() => {
    const onKeyDown = (event: globalThis.KeyboardEvent) => {
      const target = document.activeElement as HTMLElement;
      const typing = /INPUT|TEXTAREA|SELECT/.test(target.tagName) || target.isContentEditable;
      const isShortcut = (event.key === '/' && !typing)
        || (event.key.toLowerCase() === 'k' && (event.ctrlKey || event.metaKey));
      if (isShortcut && !dialog.current?.open) {
        event.preventDefault();
        openRef.current();
      }
    };
    document.addEventListener('keydown', onKeyDown);
    return () => document.removeEventListener('keydown', onKeyDown);
  }, []);

  useEffect(() => {
    list.current?.children[selected]?.scrollIntoView({block: 'nearest'});
  }, [selected, result]);

  const onInputKeyDown = (event: KeyboardEvent) => {
    if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
      event.preventDefault();
      if (shown.length) {
        setSelected((selected + (event.key === 'ArrowDown' ? 1 : -1) + shown.length) % shown.length);
      }
    } else if (event.key === 'Enter' && !event.nativeEvent.isComposing) {
      event.preventDefault();
      if (shown[selected]) {
        dialog.current?.close();
        history.push(getUrl(shown[selected]));
      }
    }
  };

  let hint = '';
  if (failed) {
    hint = text.error;
  } else if (!query.trim()) {
    hint = text.empty;
  } else if (!result) {
    hint = text.loading;
  } else if (!shown.length) {
    hint = `${text.none} "${query.trim()}".`;
  } else if (result.sections.length > LIMIT) {
    hint = `${result.sections.length} ${text.more}`;
  }

  let note = '';
  if (shown.length && result?.corrected) {
    note = `${text.none} "${query.trim()}". ${text.corrected} "${result.words.join(' ')}":`;
  } else if (shown.length && result?.partial) {
    note = text.partial;
  }

  return (
    <>
      <button type="button" className={styles.button} aria-label={text.button} aria-haspopup="dialog" onClick={open}>
        <SearchIcon size={18} />
        <span>{text.button}</span>
        <kbd>/</kbd>
      </button>
      {/* eslint-disable-next-line jsx-a11y/click-events-have-key-events, jsx-a11y/no-noninteractive-element-interactions */}
      <dialog
        ref={dialog}
        className={styles.dialog}
        aria-label={text.button}
        onClick={(event) => { if (event.target === dialog.current) dialog.current.close(); }}>
        <div className={styles.box}>
          <SearchIcon size={20} />
          <input
            ref={input}
            type="search"
            value={query}
            placeholder={text.placeholder}
            aria-label={text.button}
            autoComplete="off"
            spellCheck={false}
            onChange={(event) => { setQuery(event.target.value); setSelected(0); }}
            onKeyDown={onInputKeyDown}
          />
          <button type="button" onClick={() => dialog.current?.close()}>{text.close}</button>
        </div>
        {note && <p className={styles.note}>{note}</p>}
        {shown.length > 0 && (
          <ul ref={list} className={styles.results}>
            {shown.map((section, i) => (
              <li key={section.page.url + section.anchor}>
                <Link
                  to={getUrl(section)}
                  autoAddBaseUrl={false}
                  aria-current={i === selected}
                  onClick={(event) => {
                    if (!event.ctrlKey && !event.metaKey && !event.shiftKey) dialog.current?.close();
                  }}>
                  <strong><Marked text={section.heading} words={result!.words} /></strong>
                  <span className={styles.path}>
                    {[section.page.path, section.anchor && section.title].filter(Boolean).join(' › ')}
                  </span>
                  <span className={styles.excerpt}>
                    <Marked text={getExcerpt(section.text, result!.words)} words={result!.words} />
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        )}
        <p className={styles.hint} aria-live="polite" hidden={!hint}>{hint}</p>
      </dialog>
    </>
  );
}
