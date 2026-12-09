---
title: 'smtp-open-relay: Linux SMTP Open Relay Misconfigured'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Linux
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/smtp-open-relay.yaml
biupoc_url: https://poc.biu.life/ti/FVI5Q-4RF9tVIWlw8JNc4QZbJ70p0I-3QXoVAV0cFGkn5rks4_b-2bi3IN8Fn271zqnFZVlTRCHVyfEvFn69MtVbFdAEopm-
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/smtp-open-relay.yaml
- https://superuser.com/questions/1483747/smtp-open-mail-relay-vulnerability
- https://www.duocircle.com/email-security/smtp-open-relay-vulnerabilities-how-to-prevent-security-breaches
- https://luemmelsec.github.io/Pentest-Everything-SMTP/
- https://en.wikipedia.org/wiki/Open_mail_relay
- https://www.blackhillsinfosec.com/how-to-test-for-open-mail-relays/
- https://www.cyberciti.biz/tips/test-mail-server-for-an-open-relay.html
- https://theexploitlab.medium.com/exposing-smtp-misconfigurations-starttls-and-self-signed-certs-01e5ff9a3367
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
---

# smtp-open-relay: Linux SMTP Open Relay Misconfigured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FVI5Q-4RF9tVIWlw8JNc4QZbJ70p0I-3QXoVAV0cFGkn5rks4_b-2bi3IN8Fn271zqnFZVlTRCHVyfEvFn69MtVbFdAEopm-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Linux
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sendmail and Postfix were checked for proper restrictions against unauthorized relay attempts. Improper configurations allowed attackers to abuse the server for spam or denial-of-service (DoS) attacks.

## PoC

```yaml
id: smtp-open-relay

info:
  name: Linux SMTP Open Relay Misconfigured
  author: songyaeji
  severity: high
  description: |
    Sendmail and Postfix were checked for proper restrictions against unauthorized relay attempts. Improper configurations allowed attackers to abuse the server for spam or denial-of-service (DoS) attacks.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,kisa,audit,compliance

self-contained: true

code:
  - engine:
      - bash
    source: |
      if ps -ef | grep -v grep | grep -q sendmail; then
        if grep -q 'R\$.\* \$#error \$@ 5.7.1 \$: "550 Relaying denied"' /etc/mail/sendmail.cf 2>/dev/null \
          || (test -f /etc/mail/access.db && echo "[INFO] Sendmail access.db exists (relay likely restricted)"); then
          echo "[SAFE] Sendmail relay restriction is configured."
        else
          echo "[VULNERABLE] Sendmail relay restriction is missing."
        fi
      else
        echo "[INFO] Sendmail is not active."
      fi

  - engine:
      - bash
    source: |
      if systemctl is-active postfix | grep -q running; then
        mynetworks=$(grep -E '^\s*mynetworks\s*=' /etc/postfix/main.cf 2>/dev/null)
        relay_restrict=$(grep -E '^\s*smtpd_relay_restrictions\s*=.*permit_mynetworks' /etc/postfix/main.cf 2>/dev/null)
        reject_unauth=$(grep -E '^\s*smtpd_relay_restrictions\s*=.*reject_unauth_destination' /etc/postfix/main.cf 2>/dev/null)

        if [[ -z "$mynetworks" || -z "$relay_restrict" || -z "$reject_unauth" ]]; then
          echo "[VULNERABLE] Postfix relay restrictions are missing or misconfigured."
        else
          echo "[SAFE] Postfix relay restrictions are properly configured."
        fi
      else
        echo "[INFO] Postfix is not active."
      fi

    matchers:
      - type: word
        name: sendmail
        part: code_1_response
        words:
          - "[VULNERABLE]"

      - type: word
        name: postfix
        part: code_2_response
        words:
          - "[VULNERABLE]"
# digest: 490a00463044022007bbf2c607700ae13d4c405a692792e71588ae5ba345fdaf3607a3857d7407c6022078e9830186951fe00d87c820cb91bd2cde6a00a10675cdf22267e85a4a5ccf60:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smtp-open-relay-linux-smtp-open-relay-misconfigured.yaml`](../../pocs/2025/2025_smtp-open-relay-linux-smtp-open-relay-misconfigured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/smtp-open-relay.yaml
- https://superuser.com/questions/1483747/smtp-open-mail-relay-vulnerability
- https://www.duocircle.com/email-security/smtp-open-relay-vulnerabilities-how-to-prevent-security-breaches
- https://luemmelsec.github.io/Pentest-Everything-SMTP/
- https://en.wikipedia.org/wiki/Open_mail_relay
- https://www.blackhillsinfosec.com/how-to-test-for-open-mail-relays/
- https://www.cyberciti.biz/tips/test-mail-server-for-an-open-relay.html
- https://theexploitlab.medium.com/exposing-smtp-misconfigurations-starttls-and-self-signed-certs-01e5ff9a3367
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
