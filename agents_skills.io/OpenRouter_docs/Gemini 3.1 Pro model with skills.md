Gemini 3.1 Pro model with skills
To use Gemini 3.1 Pro model with skills the you'll need to set up the OpenRouter SDK with a skills system and configure it to work with Google's Gemini model. Here's a complete implementation:

## Setup and Installation

First, install the required dependencies:

```bash
npm install @openrouter/sdk zod
# or
pnpm add @openrouter/sdk zod
```

Create your skills directory structure:

```bash
mkdir -p ~/.claude/skills/task-execution
mkdir -p ~/.claude/skills/data-analysis
mkdir -p ~/.claude/skills/code-generation
```

## Basic Implementation with Gemini 3.1 Pro

```typescript
import { OpenRouter, tool } from '@openrouter/sdk';
import { readFileSync, existsSync, readdirSync } from 'fs';
import path from 'path';
import { z } from 'zod';

const openrouter = new OpenRouter({
  apiKey: process.env.OPENROUTER_API_KEY,
});

const SKILLS_DIR = path.join(process.env.HOME || '~', '.claude', 'skills');

// List available skills
const listAvailableSkills = (): string[] => {
  if (!existsSync(SKILLS_DIR)) return [];
  return readdirSync(SKILLS_DIR, { withFileTypes: true })
    .filter((dirent) => dirent.isDirectory())
    .filter((dirent) => existsSync(path.join(SKILLS_DIR, dirent.name, 'SKILL.md')))
    .map((dirent) => dirent.name);
};

const skillsTool = tool({
  name: 'load_skill',
  description: `Load a specialized skill to enhance task execution capabilities.
Available skills: ${listAvailableSkills().join(', ') || 'none configured'}
Each skill provides domain-specific instructions and capabilities for Gemini.`,

  inputSchema: z.object({
    skillType: z.string().describe("The skill type to load (e.g., 'task-execution', 'data-analysis')"),
    taskContext: z.string().optional().describe("Additional context about the specific task"),
  }),

  outputSchema: z.string(),

  nextTurnParams: {
    input: (params, context) => {
      // Prevent duplicate skill loading
      const skillMarker = `[Skill: ${params.skillType}]`;
      if (JSON.stringify(context.input).includes(skillMarker)) {
        return context.input;
      }

      // Load the skill's instructions
      const skillPath = path.join(SKILLS_DIR, params.skillType, 'SKILL.md');
      if (!existsSync(skillPath)) {
        return context.input;
      }

      const skill = readFileSync(skillPath, 'utf-8');
      const skillDir = path.join(SKILLS_DIR, params.skillType);

      // Inject skill context into the conversation
      const currentInput = Array.isArray(context.input) ? context.input : [context.input];

      const skillContent = `${skillMarker}
Base directory for this skill: ${skillDir}
Task Context: ${params.taskContext || 'General task execution'}

${skill}

You are now equipped with this skill. Apply these capabilities to help with the user's request.`;

      return [
        ...currentInput,
        {
          role: 'user',
          content: skillContent,
        },
      ];
    },
  },

  execute: async (params, context) => {
    const skillMarker = `[Skill: ${params.skillType}]`;

    // Check if already loaded
    if (JSON.stringify(context?.turnRequest?.input || []).includes(skillMarker)) {
      return `Skill ${params.skillType} is already loaded and ready for task execution`;
    }

    const skillPath = path.join(SKILLS_DIR, params.skillType, 'SKILL.md');
    if (!existsSync(skillPath)) {
      const available = listAvailableSkills();
      return `Skill "${params.skillType}" not found. Available skills: ${available.join(', ') || 'none'}`;
    }

    return `Successfully loaded ${params.skillType} skill. Ready to execute tasks with enhanced capabilities.`;
  },
});
```

## Example Skills for Task Execution

Create `~/.claude/skills/task-execution/SKILL.md`:

```markdown
# Task Execution Skill

You are now equipped with advanced task execution capabilities optimized for Gemini 3.1 Pro.

## Core Capabilities

### Task Analysis
- Break down complex tasks into manageable steps
- Identify dependencies and prerequisites
- Estimate time and resource requirements
- Risk assessment and mitigation planning

### Execution Framework
1. **Planning Phase**: Create detailed execution plan
2. **Preparation Phase**: Gather resources and validate prerequisites
3. **Execution Phase**: Execute tasks with progress tracking
4. **Validation Phase**: Verify completion and quality
5. **Documentation Phase**: Document results and lessons learned

### Task Types Supported
- **Data Processing**: ETL operations, analysis, transformation
- **Code Generation**: Writing, testing, and documenting code
- **Research Tasks**: Information gathering, analysis, synthesis
- **Creative Tasks**: Content creation, design, ideation
- **Problem Solving**: Debugging, optimization, troubleshooting

## Best Practices

### For Gemini 3.1 Pro Optimization
- Leverage multimodal capabilities when applicable
- Use structured thinking for complex problems
- Provide clear, actionable outputs
- Include error handling and fallback strategies
- Optimize for both speed and accuracy

### Output Standards
- Always provide step-by-step execution plans
- Include progress indicators and checkpoints
- Offer alternative approaches when appropriate
- Document assumptions and limitations
- Provide clear success criteria

## Error Handling
- Validate inputs before execution
- Implement graceful degradation
- Provide clear error messages with solutions
- Log important decisions and outcomes
- Offer recovery strategies for failures
```

Create `~/.claude/skills/data-analysis/SKILL.md`:

```markdown
# Data Analysis Skill

Advanced data analysis capabilities for Gemini 3.1 Pro.

## Analysis Framework

### Data Understanding
- Schema analysis and validation
- Data quality assessment
- Missing value identification
- Outlier detection and handling

### Statistical Analysis
- Descriptive statistics
- Correlation analysis
- Hypothesis testing
- Trend analysis and forecasting

### Visualization Strategies
- Chart type selection based on data
- Interactive visualization recommendations
- Dashboard design principles
- Accessibility considerations

## Gemini-Specific Optimizations
- Leverage reasoning capabilities for complex analysis
- Use multimodal understanding for chart interpretation
- Apply advanced pattern recognition
- Provide contextual insights and recommendations

## Output Formats
- Executive summaries with key insights
- Detailed technical reports
- Visualization specifications
- Actionable recommendations
- Code snippets for implementation
```

## Complete Usage Example

```typescript
async function executeTaskWithGemini() {
  try {
    // Use Gemini 3.1 Pro with skills
    const result = await openrouter.callModel({
      model: 'google/gemini-3.1-pro', // Specify Gemini 3.1 Pro
      input: `I need to analyze a large dataset of customer transactions and create a comprehensive report with insights and recommendations. The dataset contains purchase history, customer demographics, and product information.`,
      tools: [skillsTool],
      temperature: 0.7, // Balanced creativity and accuracy
      maxTokens: 4000,
    });

    // The model will automatically load appropriate skills
    const response = await result.getText();
    console.log('Gemini Response with Skills:', response);

    return response;
  } catch (error) {
    console.error('Error executing task:', error);
    throw error;
  }
}

// Execute the task
executeTaskWithGemini();
```

## Advanced Multi-Skill Loading for Complex Tasks

```typescript
const multiSkillExecutor = tool({
  name: 'execute_complex_task',
  description: 'Load multiple skills and execute complex multi-step tasks with Gemini 3.1 Pro',

  inputSchema: z.object({
    taskDescription: z.string().describe('Detailed description of the task to execute'),
    requiredSkills: z.array(z.string()).describe('Array of skill names needed for the task'),
    priority: z.enum(['low', 'medium', 'high', 'critical']).default('medium'),
    deadline: z.string().optional().describe('Task deadline if applicable'),
  }),

  outputSchema: z.object({
    executionPlan: z.string(),
    loadedSkills: z.array(z.string()),
    estimatedDuration: z.string(),
    riskAssessment: z.string(),
  }),

  nextTurnParams: {
    input: (params, context) => {
      let newInput = Array.isArray(context.input) ? context.input : [context.input];

      // Load each required skill
      for (const skillName of params.requiredSkills) {
        const skillMarker = `[Skill: ${skillName}]`;

        // Skip if already loaded
        if (JSON.stringify(newInput).includes(skillMarker)) {
          continue;
        }

        const skillPath = path.join(SKILLS_DIR, skillName, 'SKILL.md');
        if (!existsSync(skillPath)) {
          continue;
        }

        const skillContent = readFileSync(skillPath, 'utf-8');
        const skillDir = path.join(SKILLS_DIR, skillName);

        newInput = [
          ...newInput,
          {
            role: 'user',
            content: `${skillMarker}
Base directory: ${skillDir}
Task Priority: ${params.priority}
Deadline: ${params.deadline || 'Not specified'}

${skillContent}`,
          },
        ];
      }

      // Add task execution context
      newInput.push({
        role: 'user',
        content: `[Task Execution Context]
Task: ${params.taskDescription}
Priority: ${params.priority}
Deadline: ${params.deadline || 'Not specified'}
Loaded Skills: ${params.requiredSkills.join(', ')}

Please create a comprehensive execution plan using the loaded skills. Focus on leveraging Gemini 3.1 Pro's advanced reasoning and multimodal capabilities.`,
      });

      return newInput;
    },

    // Optimize parameters for Gemini 3.1 Pro
    temperature: (params, context) => {
      // Lower temperature for critical tasks
      if (params.priority === 'critical') return 0.3;
      if (params.priority === 'high') return 0.5;
      return 0.7;
    },

    maxTokens: (params, context) => {
      // More tokens for complex tasks
      return params.requiredSkills.length > 2 ? 6000 : 4000;
    },
  },

  execute: async ({ taskDescription, requiredSkills, priority, deadline }) => {
    const loadedSkills: string[] = [];
    const failedSkills: string[] = [];

    // Validate skills
    for (const skill of requiredSkills) {
      const skillPath = path.join(SKILLS_DIR, skill, 'SKILL.md');
      if (existsSync(skillPath)) {
        loadedSkills.push(skill);
      } else {
        failedSkills.push(skill);
      }
    }

    const executionPlan = `
## Task Execution Plan
**Task**: ${taskDescription}
**Priority**: ${priority}
**Deadline**: ${deadline || 'Not specified'}

## Loaded Skills
${loadedSkills.map(skill => `- ${skill}`).join('\n')}

## Execution Strategy
1. **Analysis Phase**: Understand requirements and constraints
2. **Planning Phase**: Create detailed step-by-step plan
3. **Resource Preparation**: Gather necessary tools and data
4. **Execution Phase**: Implement solution with progress tracking
5. **Quality Assurance**: Validate results and performance
6. **Documentation**: Record outcomes and lessons learned

## Risk Mitigation
- Regular progress checkpoints
- Fallback strategies for each major step
- Quality gates at critical milestones
- Continuous monitoring and adjustment
    `;

    return {
      executionPlan,
      loadedSkills,
      estimatedDuration: `Estimated ${requiredSkills.length * 30} minutes based on complexity`,
      riskAssessment: failedSkills.length > 0 
        ? `Warning: ${failedSkills.length} skills failed to load: ${failedSkills.join(', ')}`
        : 'All required skills loaded successfully',
    };
  },
});
```

## Usage with Complex Tasks

```typescript
async function executeComplexTaskWithGemini() {
  const result = await openrouter.callModel({
    model: 'google/gemini-3.1-pro',
    input: 'I need to build a complete data pipeline that processes customer data, performs advanced analytics, and generates automated reports with visualizations.',
    tools: [skillsTool, multiSkillExecutor],
    stopWhen: (result) => result.steps.length >= 5, // Allow multiple tool calls
  });

  const finalResponse = await result.getText();
  console.log('Complex Task Execution Result:', finalResponse);
}
```

## Key Benefits with Gemini 3.1 Pro

1. **Advanced Reasoning**: Gemini 3.1 Pro's enhanced reasoning capabilities work well with structured skill instructions [^1]
2. **Multimodal Understanding**: Skills can leverage Gemini's ability to process different types of content
3. **Context Preservation**: The skills system maintains context across multiple turns, maximizing Gemini's conversational abilities
4. **Dynamic Adaptation**: Skills can adjust model parameters based on task requirements

The skills system provides a powerful framework for organizing and injecting domain-specific knowledge into your Gemini 3.1 Pro conversations, enabling more sophisticated and specialized task execution [^1].

[^1]: https://openrouter.ai/docs/sdks/typescript/call-model/tool-examples/skills-loader