# Is AI on your own computer really private?

The commands from the video. Tested with Ollama 0.40.26 and Qwen3 4B on Linux.

## 1. Record what leaves your computer

```bash
ip route get 1.1.1.1                     # shows the name of your network card after "dev"
sudo tcpdump -i eth0 -w capture.pcap     # use that name instead of eth0
```

In a second terminal, ask your question:

```bash
ollama run qwen3:4b
```

Stop tcpdump with Ctrl+C and read the line "packets captured". Other programs on a normal
computer use the network too, so close your browser and other apps first, or look only for your own words:

```bash
grep -a -c "salary" capture.pcap         # 0 = your word isn't in the recording as plain text
```

Encrypted traffic doesn't show your words, so the packet count on a quiet computer is the better test.

## 2. The file that remembers your questions

```bash
cat ~/.ollama/history                    # what you typed in "ollama run"
rm ~/.ollama/history                     # delete it
export OLLAMA_NOHISTORY=1                # don't save new questions
```

On Windows the file is in `%USERPROFILE%\.ollama`. The desktop app keeps its chats separately.

## 3. Local models only

Models with `cloud` in the name run on Ollama's servers. To switch them off:

```bash
OLLAMA_NO_CLOUD=1 ollama serve
```

## 4. Is your Ollama open to others?

The default address `127.0.0.1` is only your own computer. If you set `OLLAMA_HOST=0.0.0.0`,
every device that can reach your computer can use it, without a password.
`guest.py` shows what that means. Use it only against your own machine:

```bash
python guest.py 192.168.1.20
```

## Sources

- Ollama FAQ: https://docs.ollama.com/faq
- SentinelOne and Censys on open Ollama servers (January 2026): https://www.sentinelone.com/labs/silent-brothers-ollama-hosts-form-anonymous-ai-network-beyond-platform-guardrails/
