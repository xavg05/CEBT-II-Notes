// JS counterpart of subject_paths.py: numbered reading folders, plain Obsidian folders.
// Paths are relative to the repository root (run checkers from the root).
import fs from 'node:fs';
import path from 'node:path';

const prefix = /^\d+ - /;
export const NOTES = 'notes';
export const OBSIDIAN = 'other/obsidian/CEBT-II Notes';

export function readingDir(subject, root = '.') {
  const found = fs.readdirSync(path.join(root, NOTES), {withFileTypes: true})
    .filter(e => e.isDirectory() && prefix.test(e.name) && e.name.replace(prefix, '') === subject);
  if (found.length !== 1) throw new Error(`expected one numbered notes folder for ${subject}, found ${found.length}`);
  return path.join(root, NOTES, found[0].name);
}

// notes/03 - Subject/... -> Obsidian/Subject/...; notes/extras/... -> Obsidian/Extras/...
export function nativePathFor(readingFile) {
  const [top, ...rest] = path.relative(NOTES, readingFile).split(path.sep);
  if (!rest.length) return path.join(OBSIDIAN, top);
  const folder = top === 'extras' ? 'Extras' : top.replace(prefix, '');
  return path.join(OBSIDIAN, folder, ...rest);
}

// Obsidian/Subject/... -> notes/NN - Subject/...
export function readingPathFor(nativeFile) {
  const [top, ...rest] = path.relative(OBSIDIAN, nativeFile).split(path.sep);
  if (!rest.length) return path.join(NOTES, top);
  return top === 'Extras' ? path.join(NOTES, 'extras', ...rest) : path.join(readingDir(top), ...rest);
}
