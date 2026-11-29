import { lstatSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { normalizeClients } from './adapters.mjs';
import { nativePathBoundary } from './native-paths.mjs';

export const projectConfigPath = '.pbai4devs/project.json';

function configError(message) {
  return Object.assign(new Error(`${projectConfigPath}: ${message}`), { code: 'E_PROJECT_CONFIG' });
}

export function readProjectConfigBytes(root) {
  const path = join(root, projectConfigPath);
  try {
    if (nativePathBoundary(root, projectConfigPath)) throw configError('Expected a regular file in the project.');
    if (!lstatSync(path).isFile()) throw configError('Expected a regular file in the project.');
    return readFileSync(path);
  } catch (error) {
    if (error.code === 'ENOENT') return null;
    if (error.code === 'E_PROJECT_CONFIG') throw error;
    throw configError('Unable to read the project configuration.');
  }
}

export function parseProjectConfig(bytes) {
  if (bytes == null) return null;
  let config;
  try {
    config = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes));
  } catch {
    throw configError('Invalid UTF-8 JSON.');
  }
  if (!config || config.schemaVersion !== 1 || Object.keys(config).some(key => !['schemaVersion', 'language', 'clients'].includes(key))) {
    throw configError('Expected schemaVersion 1 and the language and clients fields.');
  }
  if (!['pt', 'en', 'es'].includes(config.language)) throw configError('Language must be pt, en, or es.');
  if (!Array.isArray(config.clients) || !config.clients.length || config.clients.some(id => typeof id !== 'string' || !/^[a-z][a-z0-9-]*$/.test(id))) {
    throw configError('Clients must be a nonempty array of client IDs. Use ["none"] for shared resources only.');
  }
  let clients;
  try { clients = normalizeClients(config.clients); }
  catch { throw configError('Invalid client selection. Consult the supported client IDs.'); }
  return { schemaVersion: 1, language: config.language, clients };
}

export function readProjectConfig(root) {
  return parseProjectConfig(readProjectConfigBytes(root));
}
