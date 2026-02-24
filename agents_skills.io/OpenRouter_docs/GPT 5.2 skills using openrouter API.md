GPT 5.2 skills using openrouter API

I notice you mentioned "GPT 5.2" - as of my last update, OpenAI's latest model is GPT-4, and GPT-5 hasn't been officially released yet. However, I'll show you how to use the OpenRouter SDK with the latest available GPT models and implement the skills system. You can easily update the model name when newer versions become available.

## Setup and Installation

First, install the required dependencies:

```bash
npm install @openrouter/sdk zod
# or
pnpm add @openrouter/sdk zod
```

Create your skills directory structure:

```bash
mkdir -p ~/.claude/skills/advanced-reasoning
mkdir -p ~/.claude/skills/code-generation
mkdir -p ~/.claude/skills/data-analysis
mkdir -p ~/.claude/skills/creative-writing
```

## Implementation with Latest GPT Models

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

const gptSkillsTool = tool({
  name: 'load_gpt_skill',
  description: `Load a specialized skill optimized for GPT models to enhance capabilities.
Available skills: ${listAvailableSkills().join(', ') || 'none configured'}
Each skill provides domain-specific instructions and advanced prompting techniques.`,

  inputSchema: z.object({
    skillType: z.string().describe("The skill type to load (e.g., 'advanced-reasoning', 'code-generation')"),
    taskComplexity: z.enum(['simple', 'moderate', 'complex', 'expert']).default('moderate'),
    specialInstructions: z.string().optional().describe("Additional context or requirements"),
  }),

  outputSchema: z.object({
    status: z.string(),
    skillLoaded: z.string(),
    optimizations: z.array(z.string()),
  }),

  nextTurnParams: {
    input: (params, context) => {
      // Prevent duplicate skill loading
      const skillMarker = `[GPT-Skill: ${params.skillType}]`;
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

      // Create GPT-optimized skill injection
      const currentInput = Array.isArray(context.input) ? context.input : [context.input];

      const gptOptimizedSkillContent = `${skillMarker}
=== SKILL ACTIVATION FOR GPT MODEL ===
Skill Directory: ${skillDir}
Task Complexity: ${params.taskComplexity}
Special Instructions: ${params.specialInstructions || 'None'}

${skill}

=== GPT OPTIMIZATION NOTES ===
- Apply step-by-step reasoning for complex tasks
- Use chain-of-thought when beneficial
- Leverage your training on code, math, and reasoning
- Provide detailed explanations when requested
- Consider multiple approaches and select the best one

You are now equipped with this specialized skill. Apply it effectively to the user's request.`;

      return [
        ...currentInput,
        {
          role: 'user',
          content: gptOptimizedSkillContent,
        },
      ];
    },

    // Optimize parameters based on task complexity
    temperature: (params, context) => {
      const tempMap = {
        simple: 0.3,
        moderate: 0.5,
        complex: 0.7,
        expert: 0.8,
      };
      return tempMap[params.taskComplexity];
    },

    maxTokens: (params, context) => {
      const tokenMap = {
        simple: 2000,
        moderate: 4000,
        complex: 6000,
        expert: 8000,
      };
      return tokenMap[params.taskComplexity];
    },
  },

  execute: async (params, context) => {
    const skillMarker = `[GPT-Skill: ${params.skillType}]`;

    // Check if already loaded
    if (JSON.stringify(context?.turnRequest?.input || []).includes(skillMarker)) {
      return {
        status: 'already_loaded',
        skillLoaded: params.skillType,
        optimizations: ['Skill already active', 'Parameters already optimized'],
      };
    }

    const skillPath = path.join(SKILLS_DIR, params.skillType, 'SKILL.md');
    if (!existsSync(skillPath)) {
      const available = listAvailableSkills();
      return {
        status: 'error',
        skillLoaded: 'none',
        optimizations: [`Skill "${params.skillType}" not found. Available: ${available.join(', ')}`],
      };
    }

    const optimizations = [
      `Temperature set to ${params.taskComplexity} level`,
      'Token limit optimized for task complexity',
      'GPT-specific prompting techniques activated',
      'Chain-of-thought reasoning enabled',
    ];

    return {
      status: 'success',
      skillLoaded: params.skillType,
      optimizations,
    };
  },
});
```

## Example Skills for GPT Models

Create `~/.claude/skills/advanced-reasoning/SKILL.md`:

```markdown
# Advanced Reasoning Skill for GPT Models

You are now equipped with advanced reasoning capabilities optimized for GPT architecture.

## Core Reasoning Framework

### Step-by-Step Analysis
1. **Problem Decomposition**: Break complex problems into manageable components
2. **Information Gathering**: Identify what information is available and what's missing
3. **Hypothesis Formation**: Generate multiple potential solutions or explanations
4. **Evidence Evaluation**: Assess the strength of evidence for each hypothesis
5. **Logical Inference**: Apply deductive and inductive reasoning
6. **Conclusion Synthesis**: Combine insights into coherent conclusions

### GPT-Optimized Techniques

#### Chain-of-Thought Reasoning
- Think through problems step by step
- Show your work and reasoning process
- Identify assumptions and validate them
- Consider alternative perspectives

#### Multi-Step Problem Solving
- Define the problem clearly
- Identify constraints and requirements
- Generate multiple solution approaches
- Evaluate trade-offs and select optimal approach
- Implement solution with verification steps

#### Critical Thinking Patterns
- Question assumptions and biases
- Look for logical fallacies
- Consider counterarguments
- Validate conclusions with evidence
- Acknowledge uncertainty when appropriate

## Reasoning Strategies

### For Mathematical Problems
- Start with known formulas and principles
- Work through examples step by step
- Check answers using alternative methods
- Explain the mathematical intuition

### For Logical Puzzles
- Map out all given information
- Identify logical relationships
- Use process of elimination
- Test hypotheses systematically

### For Complex Analysis
- Break down into sub-problems
- Analyze each component thoroughly
- Synthesize findings into bigger picture
- Consider implications and consequences

## Quality Assurance
- Double-check reasoning at each step
- Look for internal consistency
- Verify conclusions match evidence
- Provide confidence levels when appropriate
```

Create `~/.claude/skills/code-generation/SKILL.md`:

```markdown
# Code Generation Skill for GPT Models

Advanced code generation capabilities leveraging GPT's programming knowledge.

## Code Generation Framework

### Planning Phase
1. **Requirements Analysis**: Understand functional and non-functional requirements
2. **Architecture Design**: Plan overall structure and components
3. **Technology Selection**: Choose appropriate languages, frameworks, and tools
4. **Implementation Strategy**: Define development approach and milestones

### Implementation Standards

#### Code Quality
- Write clean, readable, and maintainable code
- Follow language-specific best practices and conventions
- Include comprehensive error handling
- Add meaningful comments and documentation
- Implement proper logging and debugging features

#### Testing Strategy
- Write unit tests for core functionality
- Include integration tests where appropriate
- Provide test data and mock objects
- Document testing procedures

#### Security Considerations
- Validate all inputs and sanitize outputs
- Implement proper authentication and authorization
- Follow security best practices for the target platform
- Consider common vulnerabilities (OWASP Top 10)

## GPT-Specific Optimizations

### Leveraging Training Data
- Apply knowledge of popular libraries and frameworks
- Use established patterns and idioms
- Reference official documentation and best practices
- Incorporate community standards and conventions

### Code Explanation
- Provide detailed comments explaining complex logic
- Include usage examples and documentation
- Explain design decisions and trade-offs
- Offer alternative implementations when relevant

### Debugging and Optimization
- Identify potential issues and edge cases
- Suggest performance optimizations
- Provide troubleshooting guidance
- Include monitoring and maintenance considerations

## Output Standards
- Complete, runnable code examples
- Clear documentation and usage instructions
- Error handling and edge case coverage
- Performance and scalability considerations
- Deployment and maintenance guidance
```

## Usage Examples

### Basic Usage with Latest GPT Model

```typescript
async function useGPTWithSkills() {
  try {
    // Use the latest available GPT model (update model name as needed)
    const result = await openrouter.callModel({
      model: 'openai/gpt-4-turbo', // Use latest available GPT model
      input: `I need to solve a complex optimization problem involving resource allocation across multiple departments with budget constraints and performance targets.`,
      tools: [gptSkillsTool],
      temperature: 0.7,
      maxTokens: 6000,
    });

    const response = await result.getText();
    console.log('GPT Response with Skills:', response);
    return response;

  } catch (error) {
    console.error('Error using GPT with skills:', error);
    throw error;
  }
}

// Execute with advanced reasoning skill
useGPTWithSkills();
```

### Multi-Skill Complex Task Execution

```typescript
const gptMultiSkillExecutor = tool({
  name: 'execute_with_multiple_skills',
  description: 'Load multiple skills and execute complex tasks optimized for GPT models',

  inputSchema: z.object({
    taskDescription: z.string(),
    requiredSkills: z.array(z.string()),
    outputFormat: z.enum(['detailed', 'summary', 'code', 'analysis']).default('detailed'),
    iterativeRefinement: z.boolean().default(false),
  }),

  outputSchema: z.object({
    executionPlan: z.string(),
    skillsLoaded: z.array(z.string()),
    gptOptimizations: z.array(z.string()),
  }),

  nextTurnParams: {
    input: (params, context) => {
      let newInput = Array.isArray(context.input) ? context.input : [context.input];

      // Load each required skill with GPT optimizations
      for (const skillName of params.requiredSkills) {
        const skillMarker = `[GPT-Skill: ${skillName}]`;

        if (JSON.stringify(newInput).includes(skillMarker)) {
          continue;
        }

        const skillPath = path.join(SKILLS_DIR, skillName, 'SKILL.md');
        if (!existsSync(skillPath)) {
          continue;
        }

        const skillContent = readFileSync(skillPath, 'utf-8');

        newInput = [
          ...newInput,
          {
            role: 'user',
            content: `${skillMarker}
=== GPT MULTI-SKILL ACTIVATION ===
Skill: ${skillName}
Output Format: ${params.outputFormat}
Iterative Refinement: ${params.iterativeRefinement ? 'Enabled' : 'Disabled'}

${skillContent}

=== GPT INTEGRATION NOTES ===
- Combine this skill with others for comprehensive solutions
- Use your extensive training data to enhance skill effectiveness
- Apply appropriate reasoning patterns based on task type
- Provide structured outputs matching the requested format`,
          },
        ];
      }

      // Add comprehensive task context
      newInput.push({
        role: 'user',
        content: `=== COMPREHENSIVE TASK EXECUTION ===
Task: ${params.taskDescription}
Required Skills: ${params.requiredSkills.join(', ')}
Output Format: ${params.outputFormat}
Iterative Refinement: ${params.iterativeRefinement}

Please execute this task using all loaded skills. Leverage GPT's strengths in:
- Pattern recognition and synthesis
- Multi-domain knowledge integration
- Step-by-step reasoning
- Creative problem-solving
- Code generation and analysis

Provide a comprehensive solution that demonstrates the effective use of all loaded skills.`,
      });

      return newInput;
    },

    temperature: (params, context) => {
      // Adjust based on output format
      const tempMap = {
        code: 0.3,
        analysis: 0.5,
        summary: 0.6,
        detailed: 0.7,
      };
      return tempMap[params.outputFormat];
    },
  },

  execute: async ({ taskDescription, requiredSkills, outputFormat, iterativeRefinement }) => {
    const skillsLoaded: string[] = [];
    const gptOptimizations: string[] = [];

    // Validate and load skills
    for (const skill of requiredSkills) {
      const skillPath = path.join(SKILLS_DIR, skill, 'SKILL.md');
      if (existsSync(skillPath)) {
        skillsLoaded.push(skill);
      }
    }

    // GPT-specific optimizations
    gptOptimizations.push(
      'Chain-of-thought reasoning activated',
      'Multi-skill integration enabled',
      `Output format optimized for ${outputFormat}`,
      'GPT knowledge base integration active'
    );

    if (iterativeRefinement) {
      gptOptimizations.push('Iterative refinement process enabled');
    }

    const executionPlan = `
## GPT Multi-Skill Execution Plan

### Task Overview
${taskDescription}

### Loaded Skills
${skillsLoaded.map(skill => `- ${skill}: Specialized capabilities loaded`).join('\n')}

### GPT Optimization Strategy
${gptOptimizations.map(opt => `- ${opt}`).join('\n')}

### Execution Approach
1. **Skill Integration**: Combine loaded skills for comprehensive solution
2. **GPT Reasoning**: Apply step-by-step analysis and synthesis
3. **Knowledge Synthesis**: Leverage extensive training data
4. **Quality Assurance**: Validate outputs and provide alternatives
5. **Format Optimization**: Structure output according to requirements

### Expected Outcomes
- Comprehensive solution utilizing all loaded skills
- GPT-optimized reasoning and analysis
- High-quality output in requested format
- Actionable insights and recommendations
    `;

    return {
      executionPlan,
      skillsLoaded,
      gptOptimizations,
    };
  },
});
```

### Complete Usage Example

```typescript
async function executeComplexTaskWithGPT() {
  try {
    const result = await openrouter.callModel({
      // Update this to GPT-5.2 when available
      model: 'openai/gpt-4-turbo', // or 'openai/gpt-5' when released
      input: `I need to create a comprehensive machine learning pipeline that includes data preprocessing, feature engineering, model selection, training, evaluation, and deployment. The solution should be production-ready with monitoring and maintenance procedures.`,
      tools: [gptSkillsTool, gptMultiSkillExecutor],
      stopWhen: (result) => result.steps.length >= 8, // Allow multiple iterations
      temperature: 0.6,
      maxTokens: 8000,
    });