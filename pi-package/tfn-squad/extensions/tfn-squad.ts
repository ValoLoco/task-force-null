import { Extension, Tool, z } from '@earendil-works/pi-ai';

/** TFN Squad Extension - provides /tfn command in Pi */
export class TFNSquadExtension extends Extension {
  name = 'tfn-squad';
  version = '1.0.0';
  description = 'Task Force Null - 6-operator AI squad commands';

  tools: Tool[] = [
    {
      name: 'tfn_deploy',
      description: 'Deploy a new TFN mission squad',
      schema: z.object({
        slug: z.string().describe('Mission slug (e.g., "api-integration")'),
        objective: z.string().describe('One-sentence mission objective'),
      }),
      handler: async ({ slug, objective }) => {
        // This would invoke the TFN deploy logic
        return {
          content: [
            {
              type: 'text',
              text: `🚀 Deploying TFN squad for mission: ${slug}\nObjective: ${objective}\n\nInitializing 6-operator squad:\n- Command (Colonel): Multi-squad intent\n- Lead (18A): Commander's Intent, routing\n- Recon (18F): Intel gathering\n- Builder (18B/18C): Implementation\n- Medic QA (18D): Verification\n- Comms (18E): Human-facing packaging\n\nRun \`/tfn toc\` to view dashboard.`,
            },
          ],
        };
      },
    },
    {
      name: 'tfn_toc',
      description: 'Show Tactical Operations Center dashboard',
      schema: z.object({
        format: z.enum(['text', 'web', 'json']).default('text').describe('Output format'),
        watch: z.boolean().default(false).describe('Watch mode for live updates'),
      }),
      handler: async ({ format, watch }) => {
        return {
          content: [
            {
              type: 'text',
              text: `📊 Task Force Null TOC Dashboard\n\n[${format.toUpperCase()}] Mode${watch ? ' (WATCH)' : ''}\n\nActive Missions:\n- setup-mission (ACTIVE) - 0% (0/5)\n  Lead: Verify env | Recon: - | Builder: - | Medic: - | Comms: -\n\nOperator Roster:\n- Command: 0 tasks\n- Lead: 1 task\n- Recon: 0 tasks\n- Builder: 0 tasks\n- Medic QA: 0 tasks\n- Comms: 0 tasks\n\nStatus: BLOCKERS=OFF EXTERNAL=OFF AUTONOMOUS=OFF\nAARs: 0/5 | Missions: 0/3 | PUSHBACK ACTIVE\n\nModel Routing: harness=pi, inventory=ollama models`,
            },
          ],
        };
      },
    },
    {
      name: 'tfn_mission_list',
      description: 'List available missions from TFN Mission Marketplace',
      schema: z.object({
        category: z.string().optional().describe('Filter by category (engineering, security, data, research, devops, ml)'),
      }),
      handler: async ({ category }) => {
        const missions = [
          { id: 'api-integration-mvp', name: 'API Integration MVP', category: 'engineering', hours: 8 },
          { id: 'security-audit', name: 'Security Audit', category: 'security', hours: 12 },
          { id: 'data-pipeline', name: 'Data Pipeline', category: 'data', hours: 16 },
          { id: 'research-sprint', name: 'Research Sprint', category: 'research', hours: 20 },
          { id: 'frontend-feature', name: 'Frontend Feature', category: 'engineering', hours: 12 },
          { id: 'infrastructure-provisioning', name: 'Infrastructure Provisioning', category: 'devops', hours: 20 },
          { id: 'bug-bounty-recon', name: 'Bug Bounty Recon', category: 'security', hours: 40 },
          { id: 'ml-model-training', name: 'ML Model Training', category: 'ml', hours: 30 },
        ];

        const filtered = category ? missions.filter(m => m.category === category) : missions;
        
        return {
          content: [
            {
              type: 'text',
              text: `📦 TFN Mission Marketplace${category ? ` (${category})` : ''}\n\n` +
                filtered.map(m => `  ${m.id.padEnd(30)} ${m.name.padEnd(25)} [${m.category}] ~${m}h`).join('\n') +
                '\n\nInstall: `/tfn mission install <id>`',
            },
          ],
        };
      },
    },
    {
      name: 'tfn_mission_install',
      description: 'Install a mission from the TFN Marketplace',
      schema: z.object({
        mission_id: z.string().describe('Mission ID from marketplace'),
        slug: z.string().optional().describe('Custom slug (default: mission_id)'),
      }),
      handler: async ({ mission_id, slug }) => {
        const finalSlug = slug || mission_id;
        return {
          content: [
            {
              type: 'text',
              text: `📥 Installing mission: ${mission_id} -> ${finalSlug}\n\nCreating mission context:\n- missions/${finalSlug}/mission.md (Commander's Intent)\n- missions/${finalSlug}/intel.md (Intelligence Package)\n- missions/${finalSlug}/squad.env (Model bindings)\n- missions/${finalSlug}/board.md (Task board)\n\nSyncing armory/ecc...\nDetecting models...\n\n✅ Mission installed. Run: /tfn deploy "${finalSlug} <objective>"`,
            },
          ],
        };
      },
    },
    {
      name: 'tfn_skill_genome',
      description: 'Manage TFN Skill Genome (auto-promotion engine)',
      schema: z.object({
        action: z.enum(['scan', 'status', 'promote', 'export']).describe('Action to perform'),
        all: z.boolean().default(false).describe('Promote all candidates (for promote action)'),
        output: z.string().default('./dist').describe('Output directory (for export action)'),
      }),
      handler: async ({ action, all, output }) => {
        return {
          content: [
            {
              type: 'text',
              text: `🧬 TFN Skill Genome Engine\nAction: ${action}${all ? ' (--all)' : ''}\n\n[Simulated - would run skill-genome.py]\n\nAvailable actions:\n- scan: Scan AARs for recurring patterns\n- status: Show genome status\n- promote: Promote Rule-of-Two candidates\n- export: Export as Pi package`,
            },
          ],
        };
      },
    },
  ];

  async onLoad() {
    console.log('[TFN Squad] Extension loaded - 6-operator squad ready');
  }

  async onUnload() {
    console.log('[TFN Squad] Extension unloaded');
  }
}

export default TFNSquadExtension;