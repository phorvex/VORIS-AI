# VORIS with Neural-Chat LLM - Quick Start

## 🚀 Start VORIS

```bash
cd /run/media/phorvex/PHORVEX-SSD/VORIS
python voris.py
```

You should see:
```
LLMEngine connected to Ollama at http://localhost:11434 with model: neural-chat
LLM Engine initialized: neural-chat
```

## 💬 Talk to VORIS

### Using Text Commands
```bash
VORIS> help                      # Show available commands
VORIS> status                    # System status
VORIS> What is Python?           # Ask anything (LLM responds)
VORIS> Tell me a joke            # Natural language queries
VORIS> exit                      # Shutdown
```

### Using Voice (Linux)
```bash
VORIS> voris                     # Wake word to start listening
*Speak your command...*
```

## ⚡ Performance Tips

1. **First Query**: Takes 2-3 minutes (model loading from disk)
   - Just wait, subsequent queries are fast
   - Or use keyword commands while waiting

2. **Keyword Commands**: Instant (<100ms)
   - `help`, `status`, `timeline`, `calculate`

3. **Natural Language**: 2-5 seconds
   - Questions, conversations, open-ended prompts

## 📊 Status Check

```bash
# Check if Ollama is running
systemctl status ollama

# List available models
ollama list

# Should show:
# neural-chat:latest
# dolphin-mixtral:latest (if installed)
```

## 🔧 Configuration

Edit `config/config.yaml`:

```yaml
llm:
  enabled: true              # Enable/disable LLM
  model: "neural-chat"       # Which model to use
  host: "localhost"          # Ollama host
  port: 11434                # Ollama port
  temperature: 0.7           # 0=deterministic, 1=creative
  max_tokens: 500            # Max response length
```

## 🎯 Example Conversations

```
User: What can you do?
VORIS: I can help with system monitoring, calculations, media playback, 
       and answer your questions using natural language processing...

User: Tell me about Python
VORIS: Python is a high-level programming language known for simplicity 
       and readability. It's used in web development, data science...

User: Calculate 15 * 12
VORIS: 15 * 12 = 180

User: What's my system status?
VORIS: All systems are operating normally. CPU at 45%, Memory at 60%...
```

## 🚨 Troubleshooting

### Ollama not responding
```bash
# Restart Ollama
sudo systemctl restart ollama

# Wait for startup
sleep 5

# Verify
curl http://localhost:11434/api/tags
```

### Slow responses
```bash
# First response: Normal (2-3 minutes for model load)
# Subsequent: Should be 2-5 seconds

# If slower:
# 1. Check CPU: top
# 2. Check Memory: free -h
# 3. Check GPU: rocm-smi
```

### Out of memory
```bash
# Check available RAM
free -h

# If too low:
# - Close other applications
# - Use different model (smaller quantization)
# - Add more swap: fallocate -l 4G /swapfile
```

### LLM disabled
```bash
# Check logs for errors
journalctl -u ollama -n 20

# Verify connection
curl -v http://localhost:11434/api/tags

# Ensure neural-chat is downloaded
ollama pull neural-chat
```

## 📚 Command Reference

### Built-in Commands (Fast)
| Command | Description |
|---------|-------------|
| `help` | Show this help |
| `status` | System status |
| `timeline` | Event history |
| `calculate EXPR` | Math evaluation |
| `diagnose` | Run diagnostics |
| `play FILE` | Play media |
| `pause` | Pause media |
| `stop` | Stop media |
| `exit` | Shutdown |

### Natural Language (LLM - any question)
- Ask about anything
- Get explanations
- Have conversations
- Request help

## 💡 Tips & Tricks

1. **Combine Commands**: Use 'timeline' then ask LLM to analyze it
2. **Context Awareness**: LLM knows your system status
3. **Calculations**: Use built-in 'calculate' for instant math
4. **Hybrid Requests**: "What's my status and how can I optimize it?"

## 📖 Full Documentation

See `LLM_INTEGRATION_STATUS.md` for detailed documentation.

## ✅ All Systems Ready

You now have a fully operational AI assistant with:
- ✅ Local LLM (Neural-Chat 7B)
- ✅ Natural language understanding
- ✅ System monitoring
- ✅ Voice interface
- ✅ Media playback
- ✅ Diagnostics & repair
- ✅ Complete offline operation

**Enjoy VORIS!** 🎉

---

*For issues or questions, check the logs or read the full documentation.*
