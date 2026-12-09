---
title: 'linux-legacy-services-enabled: DoS Vulnerable Service Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: linux-legacy-services-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-legacy-services-enabled.yaml
biupoc_url: https://poc.biu.life/ti/AkEHt4SGyzrB5uo03sZ1varWTBEmhGXCqeR7kfMlnJhbT0BrX_D3ITDiVdtTWiPWZZRbYvHbI52cJDhrWAJ-e788BTuIUlGQ3Ig
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-legacy-services-enabled.yaml
- https://cve.imfht.com/poc_detail/7b16de2fb4dfe7311a64acef2539958a9fcc3862
- https://github.com/projectdiscovery/nuclei-templates
---

# linux-legacy-services-enabled: DoS Vulnerable Service Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AkEHt4SGyzrB5uo03sZ1varWTBEmhGXCqeR7kfMlnJhbT0BrX_D3ITDiVdtTWiPWZZRbYvHbI52cJDhrWAJ-e788BTuIUlGQ3Ig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：linux-legacy-services-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Services such as echo, discard, daytime, and chargen were enabled on the system, allowing attackers to exploit them to extract system information or launch denial-of-service (DoS) attacks.These legacy services were required to be disabled unless explicitly needed.

## PoC

```yaml
id: linux-legacy-services-enabled

info:
  name: DoS Vulnerable Service Enabled
  author: songyaeji
  severity: high
  description: |
    Services such as echo, discard, daytime, and chargen were enabled on the system, allowing attackers to exploit them to extract system information or launch denial-of-service (DoS) attacks.These legacy services were required to be disabled unless explicitly needed.
  reference:
    - https://isms.kisa.or.kr
  tags: local,linux,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - bash
    source: |
      if [ -f "/etc/xinetd.d/echo" ] && grep -iq 'disable[[:space:]]*=[[:space:]]*no' "/etc/xinetd.d/echo"; then
        echo "[VULNERABLE] echo service is enabled in /etc/xinetd.d/echo"
      else
        echo "[SAFE] echo service is disabled or not present"
      fi

  - engine:
      - bash
    source: |
      if [ -f "/etc/xinetd.d/discard" ] && grep -iq 'disable[[:space:]]*=[[:space:]]*no' "/etc/xinetd.d/discard"; then
        echo "[VULNERABLE] discard service is enabled in /etc/xinetd.d/discard"
      else
        echo "[SAFE] discard service is disabled or not present"
      fi

  - engine:
      - bash
    source: |
      if [ -f "/etc/xinetd.d/daytime" ] && grep -iq 'disable[[:space:]]*=[[:space:]]*no' "/etc/xinetd.d/daytime"; then
        echo "[VULNERABLE] daytime service is enabled in /etc/xinetd.d/daytime"
      else
        echo "[SAFE] daytime service is disabled or not present"
      fi

  - engine:
      - bash
    source: |
      if [ -f "/etc/xinetd.d/chargen" ] && grep -iq 'disable[[:space:]]*=[[:space:]]*no' "/etc/xinetd.d/chargen"; then
        echo "[VULNERABLE] chargen service is enabled in /etc/xinetd.d/chargen"
      else
        echo "[SAFE] chargen service is disabled or not present"
      fi

    matchers:
      - type: word
        name: echo
        part: code_1_response
        words:
          - "[VULNERABLE]"

      - type: word
        name: daytime
        part: code_2_response
        words:
          - "[VULNERABLE]"

      - type: word
        name: chargen
        part: code_3_response
        words:
          - "[VULNERABLE]"

      - type: word
        name: discard
        part: code_4_response
        words:
          - "[VULNERABLE]"
# digest: 4a0a0047304502202cf91c265090819bbe6e79552565776586d650aba479c020577e231fe19482af022100d2ed2e30103881d316dbe4f9d4b517a6e63b4c44a950ce6c5f1468f23914491d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-legacy-services-enabled-dos-vulnerable-service-enabled.yaml`](../../pocs/2025/2025_linux-legacy-services-enabled-dos-vulnerable-service-enabled.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-legacy-services-enabled.yaml
- https://cve.imfht.com/poc_detail/7b16de2fb4dfe7311a64acef2539958a9fcc3862
- https://github.com/projectdiscovery/nuclei-templates
