---
title: 'tcpwrapper-access: TCP Wrapper Access Control Check'
cve: ''
severity: 低危
type: ''
vendor: ''
product: tcpwrapper
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/tcpwrapper-access.yaml
biupoc_url: https://poc.biu.life/ti/jxTaav506fBhrT5GjtoduLiR1pKn6MijU2YUa0p-pKRfbuIGf4wKqIujyhuiElwZU12NWXvzrRyM7SlGxyNLNCAE4A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/tcpwrapper-access.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/acf069c904d56668aeaebde1693eb24ead4d1e8e
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/security_guide/sect-security_guide-tcp_wrappers_and_xinetd-tcp_wrappers_configuration_files
- https://en.wikipedia.org/wiki/TCP_Wrappers
- https://www.cyberciti.biz/faq/tcp-wrappers-hosts-allow-deny-tutorial/
- https://oneuptime.com/blog/post/2026-02-21-how-to-use-ansible-to-configure-tcp-wrappers/view
- https://www.twingate.com/blog/glossary/tcp-wrapper
- https://blog.devops.dev/tcp-wrappers-in-linux-complete-security-guide-2026-e130af3972f1
- https://security.stackexchange.com/questions/23407/how-to-bypass-tcpwrapped-with-nmap-scan
---

# tcpwrapper-access: TCP Wrapper Access Control Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jxTaav506fBhrT5GjtoduLiR1pKn6MijU2YUa0p-pKRfbuIGf4wKqIujyhuiElwZU12NWXvzrRyM7SlGxyNLNCAE4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：tcpwrapper
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checked if IP and port restrictions were properly applied using TCP Wrapper (/etc/hosts.allow and /etc/hosts.deny). Reported systems as vulnerable if unrestricted remote access (e.g. Telnet, RSH, SSH) was possible.

## PoC

```yaml
id: tcpwrapper-access

info:
  name: TCP Wrapper Access Control Check
  author: songyaeji
  severity: low
  description: |
    Checked if IP and port restrictions were properly applied using TCP Wrapper (/etc/hosts.allow and /etc/hosts.deny). Reported systems as vulnerable if unrestricted remote access (e.g. Telnet, RSH, SSH) was possible.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      echo "[*] Checking /etc/hosts.deny (default deny policy)"
      if grep -Eq "^[[:space:]]*ALL:[[:space:]]*ALL" /etc/hosts.deny; then
        echo "[SAFE] /etc/hosts.deny has ALL:ALL policy"
      else
        echo "[VULNERABLE] /etc/hosts.deny is missing ALL:ALL (default deny)"
      fi

  - engine:
      - sh
      - bash
    source: |
      echo "[*] Checking sshd allow policy in /etc/hosts.allow"
      if grep -Eq "^[[:space:]]*sshd" /etc/hosts.allow; then
        if grep -Eq "^[[:space:]]*sshd:[[:space:]]*ALL" /etc/hosts.allow; then
          echo "[VULNERABLE] sshd allows ALL hosts (too permissive)"
        else
          echo "[SAFE] sshd-specific allow policy found with restrictions"
        fi
      else
        echo "[VULNERABLE] No sshd-specific allow policy found"
      fi

    matchers:
      - type: word
        name: hosts.deny
        part: code_1_response
        words:
          - "[VULNERABLE]"

      - type: word
        name: sshd
        part: code_2_response
        words:
          - "[VULNERABLE]"
# digest: 4b0a00483046022100aaf438d9d1df7bb250887b6732f0c1238fd0baa0b46cdd3bfcb9294e178624dd0221008dc264a278dc80cdb7f50423f878c08b49b46e0c097519dadeddf0642e74072f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tcpwrapper-access-tcp-wrapper-access-control-check.yaml`](../../pocs/2025/2025_tcpwrapper-access-tcp-wrapper-access-control-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/tcpwrapper-access.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/tcpwrapper-access.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/acf069c904d56668aeaebde1693eb24ead4d1e8e
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/security_guide/sect-security_guide-tcp_wrappers_and_xinetd-tcp_wrappers_configuration_files
- https://en.wikipedia.org/wiki/TCP_Wrappers
- https://www.cyberciti.biz/faq/tcp-wrappers-hosts-allow-deny-tutorial/
- https://oneuptime.com/blog/post/2026-02-21-how-to-use-ansible-to-configure-tcp-wrappers/view
- https://www.twingate.com/blog/glossary/tcp-wrapper
- https://blog.devops.dev/tcp-wrappers-in-linux-complete-security-guide-2026-e130af3972f1
- https://security.stackexchange.com/questions/23407/how-to-bypass-tcpwrapped-with-nmap-scan
