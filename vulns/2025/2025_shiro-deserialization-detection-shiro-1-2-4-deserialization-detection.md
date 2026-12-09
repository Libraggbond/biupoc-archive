---
title: 'shiro-deserialization-detection: Shiro <= 1.2.4 Deserialization Detection'
cve: ''
severity: ''
type: ''
vendor: apache
product: Shiro
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/apache/shiro/shiro-deserialization-detection.yaml
biupoc_url: https://poc.biu.life/ti/FFJboHxFxtIQJn1p1SPEwEMxyXgFfqOBw_RhuFzKyZRXGY9ZCk6XODf5Rg8jzrzmTpJEf3sRyAE6Ty6qth5Smw0GO34zTZCjdQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/apache/shiro/shiro-deserialization-detection.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/8746
- https://s4e.io/tools/shiro-deserialization-vulnerability-scanner
- https://nvd.nist.gov/vuln/detail/CVE-2016-4437
- https://www.exploit-db.com/exploits/48410
- https://github.com/vulhub/vulhub/blob/master/shiro/CVE-2016-4437/README.md
- https://www.rapid7.com/db/modules/exploit/multi/http/shiro_rememberme_v124_deserialize/
- https://www.acunetix.com/vulnerabilities/web/apache-shiro-deserialization-rce/
---

# shiro-deserialization-detection: Shiro <= 1.2.4 Deserialization Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FFJboHxFxtIQJn1p1SPEwEMxyXgFfqOBw_RhuFzKyZRXGY9ZCk6XODf5Rg8jzrzmTpJEf3sRyAE6Ty6qth5Smw0GO34zTZCjdQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Shiro
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template is designed to detect the Shiro framework's default key vulnerabilities. It leverages 51 built-in Shiro keys to probe for potential vulnerabilities.

## PoC

```yaml
id: shiro-deserialization-detection

info:
  name: Shiro <= 1.2.4 Deserialization Detection
  author: hotpot,j4vaovo
  severity: unknown
  description: |
    This template is designed to detect the Shiro framework's default key vulnerabilities. It leverages 51 built-in Shiro keys to probe for potential vulnerabilities.
  reference:
    - https://github.com/sv3nbeast/ShiroScan
  metadata:
    max-request: 102
  tags: shiro,deserialization,rce,apache,vuln

http:
  - raw:
      - |
        GET / HTTP/1.1
        Host: {{Hostname}}
        Cookie: JSESSIONID={{randstr}};rememberMe=123;
      - |
        GET / HTTP/1.1
        Host: {{Hostname}}
        Cookie: JSESSIONID={{randstr}};rememberMe={{key}};

    payloads:
      key: helpers/wordlists/shiro_encrypted_keys.txt
    disable-cookie: true
    payload-threads: 10
    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: dsl # WAF Block Page
        dsl:
          - 'contains(header_1, "Set-Cookie") && (contains(header_1, "rememberMe=") || contains(header_1, "=deleteMe"))'
          - '!contains(header_2, "rememberMe=") && !contains(header_2, "=deleteMe")'
        condition: and

      - type: dsl
        dsl:
          - '!contains(body_2, "<p>当前访问疑似黑客攻击，已被网站管理员设置拦截并记录</p>")'
          - '!contains(body_2, "很抱歉，由于您访问的URL有可能对网站造成安全威胁，您的访问被阻断")'
        condition: and
# digest: 490a004630440220220e1d172ba246a948a7e7d1763c8a42a492d9057a8190ac5640e8dc857e6236022007dd4cab4bcb609510eb7f0872278b20f9de09aebe38e04423f8c18568d38151:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shiro-deserialization-detection-shiro-1-2-4-deserialization-detection.yaml`](../../pocs/2025/2025_shiro-deserialization-detection-shiro-1-2-4-deserialization-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/apache/shiro/shiro-deserialization-detection.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/8746
- https://s4e.io/tools/shiro-deserialization-vulnerability-scanner
- https://nvd.nist.gov/vuln/detail/CVE-2016-4437
- https://www.exploit-db.com/exploits/48410
- https://github.com/vulhub/vulhub/blob/master/shiro/CVE-2016-4437/README.md
- https://www.rapid7.com/db/modules/exploit/multi/http/shiro_rememberme_v124_deserialize/
- https://www.acunetix.com/vulnerabilities/web/apache-shiro-deserialization-rce/
