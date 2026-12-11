network-ai-assistant/
│
├── app/
│   ├── main.py
│   │
│   ├── api/
│   │   └── chat.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── llm/
│   │   ├── provider.py
│   │   └── prompts.py
│   │
│   ├── tools/
│   │   ├── registry.py
│   │   └── dhcp.py
│   │
│   ├── services/
│   │   └── conversation.py
│   │
│   └── schemas/
│       └── chat.py
│
├── tests/
│   ├── test_health.py
│   └── test_dhcp.py
│
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md