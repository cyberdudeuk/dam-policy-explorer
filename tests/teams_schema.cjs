// Validate a Teams app manifest and a Copilot declarative agent against Microsoft's own published schemas,
// bundled in @microsoft/app-manifest (pinned in package.json). Usage: node tests/teams_schema.cjs manifest.json agent.json
// Prints one JSON line: {"manifest": [errors], "agent": [errors]}. Used by tests/check_teams.py.
'use strict';
const fs = require('fs'), path = require('path');
const Ajv = require('ajv'), Ajv4 = require('ajv-draft-04'), formats = require('ajv-formats');
const base = path.join(__dirname, '..', 'node_modules', '@microsoft', 'app-manifest', 'build', 'json-schemas');
function check(schemaRel, file) {
  const schema = JSON.parse(fs.readFileSync(path.join(base, schemaRel), 'utf8'));
  const ajv = (schema.$schema || '').includes('draft-04') ? new Ajv4({allErrors: true, strict: false}) : new Ajv({allErrors: true, strict: false});
  formats(ajv); delete schema.$id;
  return ajv.validate(schema, JSON.parse(fs.readFileSync(file, 'utf8'))) ? [] : ajv.errors.map(e => `${e.instancePath || '/'} ${e.message}`);
}
const man = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const ver = String(man.manifestVersion);
process.stdout.write(JSON.stringify({
  manifest: check(`teams/v${ver}/MicrosoftTeams.schema.json`, process.argv[2]),
  agent: check('copilot/declarative-agent/v1.3/schema.json', process.argv[3]),
}) + '\n');
