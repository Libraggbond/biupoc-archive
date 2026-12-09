---
title: 'sendmail-postfix-execution-restrictions: Sendmail/Postfix Execution Restrictions Misconfigured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Sendmail Postfix
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/sendmail-postfix-execution-restrictions.yaml
biupoc_url: https://poc.biu.life/ti/AGLh6fntGbeh0y5lFOyA5ouXCxkQDV5nfK7W2j190tqV_tWFfXH0MyIQxGMccWRpUeOdFSTJ8YlcRlZcfH2SFO4YnMvIP4REVH-WYaXElC0lRH_orNVJTlwOlpQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/sendmail-postfix-execution-restrictions.yaml
---

# sendmail-postfix-execution-restrictions: Sendmail/Postfix Execution Restrictions Misconfigured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AGLh6fntGbeh0y5lFOyA5ouXCxkQDV5nfK7W2j190tqV_tWFfXH0MyIQxGMccWRpUeOdFSTJ8YlcRlZcfH2SFO4YnMvIP4REVH-WYaXElC0lRH_orNVJTlwOlpQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Sendmail Postfix
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

General users were not restricted from executing Sendmail with the q option, and the Postfix binary lacked proper permission controls.This misconfiguration allowed unauthorized users to manipulate the mail queue or disrupt mail delivery.

## PoC

```yaml
id: sendmail-postfix-execution-restrictions

info:
  name: Sendmail/Postfix Execution Restrictions Misconfigured
  author: songyaeji
  severity: medium
  description: |
    General users were not restricted from executing Sendmail with the q option, and the Postfix binary lacked proper permission controls.This misconfiguration allowed unauthorized users to manipulate the mail queue or disrupt mail delivery.
  reference:
    - https://isms.kisa.or.kr
  tags: local,linux,audit,sendmail,postfix,compliance

self-contained: true

code:
  - engine:
      - bash
    source: |
      if ! grep -qi 'restrictqrun' /etc/mail/sendmail.cf 2>/dev/null; then
        echo "[VULNERABLE] sendmail.cf missing 'restrictqrun'"
      else
        echo "[SAFE] restrictqrun option is set in sendmail.cf"
      fi

  - engine:
      - bash
    source: |
      if [ -x /usr/sbin/postfix ]; then
        PERM="$(stat -c '%A' /usr/sbin/postfix 2>/dev/null || echo '')"
        if [ "$PERM" != "-rwxr-x---" ]; then
          echo "[VULNERABLE] /usr/sbin/postfix permission is '$PERM' (expected -rwxr-x---)"
        else
          echo "[SAFE] postfix binary permission is correct"
        fi
      fi

  - engine:
      - bash
    source: |
      if getent group postfix >/dev/null 2>&1; then
        MEMBERS="$(getent group postfix | awk -F ':' '{print $4}')"
        echo "$MEMBERS" | grep -qw root || echo "[VULNERABLE] 'root' not in 'postfix' group"
      fi

    matchers:
      - type: word
        name: restrictqrun
        part: code_1_response
        words:
          - "[VULNERABLE]"

      - type: word
        name: postfix-permission
        part: code_2_response
        words:
          - "[VULNERABLE]"

      - type: word
        name: postfix-group
        part: code_3_response
        words:
          - "[VULNERABLE]"
# digest: 4a0a004730450220532eeadc9b326aedf00c342a793b477a85a927a91a2fb1ae9caf341d4f41aa32022100cad5d3ff5d3bc482a80979d50961d98d11788235a82926fcff701b4028fff58c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sendmail-postfix-execution-restrictions-sendmail-postfix-execution-restrictions-misconfigu.yaml`](../../pocs/2025/2025_sendmail-postfix-execution-restrictions-sendmail-postfix-execution-restrictions-misconfigu.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/sendmail-postfix-execution-restrictions.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/sendmail-postfix-execution-restrictions.yaml
