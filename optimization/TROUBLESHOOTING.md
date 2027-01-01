# Troubleshooting

| Symptom | Check | Action |
|---|---|---|
| Missing package | Distro/runtime compatibility | Resolve approved dependencies, avoid blindly copying package list |
| Archive rejected | Hash, path and safe member validation | Obtain pinned authorized original, don't bypass validation |
| File changed since receipt | Current vs expected digest | Stop and review rather than overwrite |
| Restore appears successful but settings differ | Actual application state | Test relevant postconditions and rollback |
| Desktop service conflict | Supported platform and approval boundary | Use a temporary profile; leave unrelated services untouched |

Do not publish private firewall/DNS rules, home paths, service binding, full package lists, network configuration or serialized application credentials.
