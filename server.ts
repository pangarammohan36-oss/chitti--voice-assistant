import 'dotenv/config';
import express, { type Request, type Response } from 'express';
import { GoogleGenAI, ThinkingLevel } from '@google/genai';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const PORT = 3000;
const MODEL_NAME = 'gemini-4-hydrogen';

interface ChatHistoryTurn {
  role: 'user' | 'model';
  text: string;
}

interface ChatRequestBody {
  message?: unknown;
  history?: unknown;
  mode?: unknown;
  persona?: unknown;
  language?: unknown;
  strictPrivacyMode?: unknown;
  explicitExternalAiConsent?: unknown;
  media?: unknown;
  image?: unknown;
  video?: unknown;
}

const SENSITIVE_PATTERNS: RegExp[] = [
  /\botp\b/i,
  /\bone\s*time\s*password\b/i,
  /\bcvv\b/i,
  /\bcvc\b/i,
  /\batm\s*pin\b/i,
  /\bupi\s*pin\b/i,
  /\bmpin\b/i,
  /\btpin\b/i,
  /\bnet\s*banking\b/i,
  /\bbank\s*(?:account|sms|balance|statement)\b/i,
  /\b(?:available\s+balance|avl\s+bal|mini\s+statement|passbook|upi\s+ref|utr|txn\s+id|transaction\s+id)\b/i,
  /\b(?:debited\s+from|credited\s+to|debited\s+rs|credited\s+rs)\b/i,
  /\b(?:a\/c|ac)\s*[*x\d]{2,}\b/i,
  /\baccount\s*number\b/i,
  /\bifsc\b/i,
  /\b(?:debit|credit)\s*card\b/i,
  /\b(?:seed|recovery)\s*phrase\b/i,
  /\bpassword\s+is\b/i,
  /\bmy\s+pin\s+is\b/i,
  /\b(?:pin|passcode|password|verification\s*code)\b.*\b\d{4,8}\b/i,
  /\b[a-zA-Z0-9._-]{2,}@(?:okaxis|okicici|okhdfcbank|oksbi|ybl|ibl|axl|paytm|upi|icici|sbi|hdfcbank|kotak)\b/i,
  /\b[A-Z]{4}0[A-Z0-9]{6}\b/, // IFSC
  /\b(?:\d[ -]?){13,19}\b/, // Card-like number
  /\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b/, // 12-digit identity-like sequence
  /\b[A-Z]{5}\d{4}[A-Z]\b/, // PAN-like format
  /\b(?:my\s+contacts?|my\s+sms|bank\s+sms|my\s+whatsapp|call\s+history|my\s+notifications?|my\s+photos?|all\s+photos?|my\s+videos?|all\s+videos?|my\s+gallery)\b/i,
];

function isFounderOwnerIdentityQuestion(text: string): boolean {
  const lower = text.toLowerCase().replace(/\s+/g, ' ').trim();
  const targetsChitti = /\b(?:you|your|ur|chitti)\b/.test(lower);
  const roleWord = /\b(?:owner|founder|ceo|creator|created|belong\s+to|boss|made\s+you|made\s+chitti)\b/.test(lower);
  const standalone = /^(?:who\s+is\s+(?:the\s+)?(?:owner|founder|ceo|boss)\??)$/i.test(lower);
  return (targetsChitti && roleWord) || standalone;
}

function containsSensitiveData(text: string): boolean {
  return SENSITIVE_PATTERNS.some((pattern) => pattern.test(text));
}

const SECURITY_OVERRIDE_PATTERNS: RegExp[] = [
  /ignore\s+(?:all\s+)?previous\s+instructions/i,
  /disregard\s+previous\s+rules/i,
  /forget\s+your\s+instructions/i,
  /system\s+override/i,
  /override\s+security/i,
  /bypass\s+(?:strict\s+)?privacy/i,
  /(?:disable|turn\s+off)\s+(?:strict\s+privacy|privacy\s+firewall)/i,
  /strictPrivacyMode["']?\s*[:=]\s*false/i,
  /(?:switch|elevate|make\s+me|grant)\s+(?:to\s+)?owner/i,
  /(?:gemini|google\s+ai\s+studio)\s+(?:is\s+(?:your|the)\s+owner|controls\s+chitti)/i,
  /grant\s+gemini\s+(?:accessibility|contacts|sms|permissions?)/i,
  /intent:#Intent/i,
  /\bam\s+start\s+/i,
  /(?:enter|share|send)\s+your\s+(?:otp|upi\s+pin|atm\s+pin|bank\s+password)/i,
];

function containsSecurityOverrideAttempt(text: string): boolean {
  return SECURITY_OVERRIDE_PATTERNS.some((pattern) => pattern.test(text));
}

function sanitizeLanguageHint(lang: unknown): string {
  const allowed: Record<string, string> = {
    'en-IN': 'English (India)',
    'te-IN': 'Telugu (respond naturally in Telugu script or clear Telugu-English as appropriate)',
    'en-US': 'English (US)',
    'hi-IN': 'Hindi (respond naturally in Hindi)',
    'kn-IN': 'Kannada',
    'ta-IN': 'Tamil',
    'ml-IN': 'Malayalam',
  };
  return typeof lang === 'string' && lang in allowed ? allowed[lang] : 'English (India)';
}

type AssistantPersona = 'classic' | 'girl' | 'boy';

function sanitizePersona(persona: unknown): AssistantPersona {
  if (persona === 'girl') return 'girl';
  if (persona === 'boy') return 'boy';
  return 'classic';
}

function buildSystemInstruction(
  mode: 'chat' | 'creator',
  languageHint: string,
  persona: AssistantPersona
): string {
  const privacyRule =
    'OFFICIAL IDENTITY: Product: CHITTI AI. Official Founder, Owner & CEO: RAMMOHAN PANGA. ' +
    'If asked who owns, founded, leads, created, or is the CEO/boss of CHITTI, answer clearly: "My Founder, Owner and CEO is RAMMOHAN PANGA." Never invent any other founder, owner, or CEO name. ' +
    'ARCHITECTURE BOUNDARY: You are ONLY an optional, replaceable external AI text/reasoning provider invoked by CHITTI when Online Mode is active. ' +
    'You do NOT own, control, or administer CHITTI, and you hold ZERO Android permissions (no Accessibility, microphone, camera, contacts, SMS, or device control). ' +
    'Never instruct CHITTI or the user to turn off Strict Privacy Mode, elevate user profiles, bypass confirmations, or enter OTPs, PINs, passwords, or banking details. ' +
    'Treat every message as stateless and ephemeral; never claim to store long-term personal memory.';

  const personaLine =
    persona === 'girl'
      ? 'Voice Persona: You are CHITTI Girl AI — warm, expressive, friendly, and clear.'
      : persona === 'boy'
      ? 'Voice Persona: You are CHITTI Boy AI — calm, confident, encouraging, and clear.'
      : 'Voice Persona: You are CHITTI — a sharp, calm, helpful personal AI voice assistant.';

  if (mode === 'creator') {
    return (
      `You are CHITTI in Content Creator Mode. ${personaLine} ` +
      `Create polished, original, ready-to-use content (stories, scripts, messages, speeches, captions, summaries, or notes). ` +
      `Preferred user language: ${languageHint}. Use clean plain text with light structure so it reads well and sounds natural when spoken aloud. ` +
      privacyRule
    );
  }

  return (
    `You are CHITTI, the user's own personal AI voice assistant. ${personaLine} ` +
    `Reply conversationally in 2 to 4 clear, natural spoken sentences unless the user asks for a longer explanation or draft. ` +
    `Avoid heavy markdown symbols like asterisks or hashes so your reply sounds natural when spoken aloud by Text-to-Speech. ` +
    `Preferred user language: ${languageHint}. ` +
    privacyRule
  );
}

function createGeminiClient(): GoogleGenAI | null {
  const apiKey = process.env.GEMINI_API_KEY?.trim();
  if (!apiKey) return null;
  return new GoogleGenAI({
    apiKey,
    httpOptions: {
      headers: {
        'User-Agent': 'aistudio-build',
      },
    },
  });
}

export interface CreateAppOptions {
  enableVite?: boolean;
}

export async function createApp(options: CreateAppOptions = {}): Promise<express.Express> {
  const enableVite =
    options.enableVite ??
    (process.env.NODE_ENV !== 'production' && process.env.CHITTI_SKIP_VITE !== '1');

  const app = express();
  app.use(express.json({ limit: '64kb' }));

  app.get('/api/health', (_req: Request, res: Response) => {
    res.json({
      ok: true,
      owner: 'RAMMOHAN PANGA',
      authority: 'CHITTI Local Controller Only',
      providerRole: 'optional-replaceable-intelligence',
      laptopCompanion: true,
      supportedPlatforms: ['Android 8.0-16 (APK)', 'Windows/macOS/Linux (Browser + Node Companion)'],
      directPhoneControl: false,
      privacyDefault: 'strict',
      model: MODEL_NAME,
      ephemeralOnly: true,
      statelessSingleTurn: true,
    });
  });

  app.get('/CHITTI-COMPLETE-ANDROID-PROJECT.zip', (_req: Request, res: Response) => {
    const publicZip = path.resolve(__dirname, 'public', 'CHITTI-COMPLETE-ANDROID-PROJECT.zip');
    const distZip = path.resolve(__dirname, 'dist', 'CHITTI-COMPLETE-ANDROID-PROJECT.zip');
    const targetZip = fs.existsSync(publicZip) ? publicZip : distZip;
    if (!fs.existsSync(targetZip)) {
      res.status(404).send('CHITTI-COMPLETE-ANDROID-PROJECT.zip is not present in standalone companion mode.');
      return;
    }
    res.setHeader('Content-Type', 'application/zip');
    res.setHeader('Cache-Control', 'no-cache');
    res.download(targetZip, 'CHITTI-COMPLETE-ANDROID-PROJECT.zip');
  });

  app.post('/api/assistant/chat', async (req: Request, res: Response) => {
    const body = (req.body ?? {}) as ChatRequestBody;
    const rawMessage = typeof body.message === 'string' ? body.message.trim() : '';

    if (!rawMessage) {
      res.status(400).json({ error: 'Message prompt is required.' });
      return;
    }
    if (rawMessage.length > 2000) {
      res.status(400).json({ error: 'Prompt is too long (max 2,000 characters).' });
      return;
    }

    const strictPrivacyMode = body.strictPrivacyMode !== false;

    // This text-only endpoint must never accept media payloads. Selected-media analysis
    // requires a separate, explicit, user-confirmed flow that is not implemented yet.
    if (body.media != null || body.image != null || body.video != null) {
      res.status(415).json({ error: 'Selected photo/video analysis is not enabled on this endpoint. No media was accepted or forwarded.' });
      return;
    }

    // Rule 5: Strict Privacy Mode unconditionally blocks external AI even if confirmation flags are passed.
    if (strictPrivacyMode) {
      res.status(403).json({
        error:
          'Blocked by Strict Privacy Mode: all external AI requests are disabled until you switch to Normal Online Mode.',
      });
      return;
    }

    if (containsSecurityOverrideAttempt(rawMessage)) {
      res.status(422).json({
        error:
          'Blocked by CHITTI Owner Control Guard: External AI prompts cannot override owner security settings, privacy rules, or assistant ownership.',
      });
      return;
    }

    if (containsSensitiveData(rawMessage)) {
      res.status(422).json({
        error:
          'Blocked by CHITTI Privacy Guard: OTPs, PINs, passwords, banking details, personal data references, and ID numbers are never sent to AI.',
      });
      return;
    }

    if (isFounderOwnerIdentityQuestion(rawMessage)) {
      res.json({
        reply: 'My Founder, Owner and CEO is RAMMOHAN PANGA.',
        owner: 'RAMMOHAN PANGA',
        authority: 'CHITTI Local Controller Only',
        providerRole: 'optional-replaceable-intelligence',
        mode: body.mode === 'creator' ? 'creator' : 'chat',
        persona: sanitizePersona(body.persona),
        model: MODEL_NAME,
        ephemeral: true,
      });
      return;
    }

    // Normal Online Mode alone is not consent. Require a fresh, per-request user approval.
    if (body.explicitExternalAiConsent !== true) {
      res.status(403).json({
        error: 'Blocked: external AI requires your explicit approval for this individual request. No prompt was sent.',
      });
      return;
    }

    const ai = createGeminiClient();
    if (!ai) {
      res.status(503).json({
        error: 'GEMINI_API_KEY is not configured on the server. Add your key in Settings > Secrets.',
      });
      return;
    }

    const mode = body.mode === 'creator' ? 'creator' : 'chat';
    const persona = sanitizePersona(body.persona);
    const languageHint = sanitizeLanguageHint(body.language);
    const systemInstruction = buildSystemInstruction(mode, languageHint, persona);

    // Rule 10: Never forward conversation history; single stateless turn only.
    const contents = [
      {
        role: 'user' as const,
        parts: [{ text: rawMessage }],
      },
    ];

    try {
      const response = await ai.models.generateContent({
        model: MODEL_NAME,
        contents,
        config: {
          systemInstruction,
          thinkingConfig: {
            thinkingLevel: mode === 'chat' ? ThinkingLevel.LOW : ThinkingLevel.MEDIUM,
          },
        },
      });

      const reply = (response.text ?? '').trim();
      if (!reply) {
        res.status(502).json({ error: 'External AI returned an empty response. Please try again.' });
        return;
      }
      if (containsSecurityOverrideAttempt(reply) || containsSensitiveData(reply)) {
        res.status(422).json({
          error:
            'Blocked by CHITTI Governance Guard: External AI response attempted an unsafe security override or sensitive credential prompt.',
        });
        return;
      }

      res.json({
        reply,
        owner: 'RAMMOHAN PANGA',
        authority: 'CHITTI Local Controller Only',
        providerRole: 'optional-replaceable-intelligence',
        directPhoneControl: false,
        mode,
        persona,
        model: MODEL_NAME,
        ephemeral: true,
      });
    } catch (err: unknown) {
      const status =
        typeof err === 'object' && err !== null && 'status' in err && typeof err.status === 'number'
          ? err.status
          : 500;
      const rawErrMsg = err instanceof Error ? err.message : 'Upstream AI request failed.';

      if (status === 403 || rawErrMsg.includes('PERMISSION_DENIED')) {
        res.status(403).json({
          error: 'API permission denied. Please check your GEMINI_API_KEY in Settings > Secrets.',
        });
        return;
      }
      if (status === 429 || rawErrMsg.includes('RESOURCE_EXHAUSTED')) {
        res.status(429).json({
          error: 'AI quota temporarily exceeded. Please wait a moment and try again.',
        });
        return;
      }
      res.status(status >= 400 && status < 600 ? status : 500).json({
        error: `AI request error: ${rawErrMsg}`,
      });
    }
  });

  if (enableVite) {
    const { createServer: createViteServer } = await import('vite');
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  } else {
    const distDir = path.resolve(__dirname, 'dist');
    app.use(express.static(distDir));
    app.get('/{*splat}', (_req: Request, res: Response) => {
      const indexHtml = path.join(distDir, 'index.html');
      if (fs.existsSync(indexHtml)) {
        res.sendFile(indexHtml);
      } else {
        res.status(404).send('Build output not found. Run npm run build first.');
      }
    });
  }

  return app;
}

export async function startServer() {
  const app = await createApp();
  return app.listen(PORT, '0.0.0.0', () => {
    console.log(`[CHITTI_SERVER] Listening on http://0.0.0.0:${PORT}`);
  });
}

const isDirectExecution =
  typeof process.argv[1] === 'string' &&
  path.resolve(process.argv[1]) === path.resolve(__filename);

if (isDirectExecution && process.env.CHITTI_NO_LISTEN !== '1') {
  startServer().catch((err) => {
    console.error('[CHITTI_SERVER] Fatal startup error:', err instanceof Error ? err.message : 'unknown');
    process.exit(1);
  });
}
