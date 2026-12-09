---
title: 'linux-root-remote-login: Linux Root Remote Login Enabled - Misconfig'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Linux Root Remote Login
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-root-remote-login.yaml
biupoc_url: https://poc.biu.life/ti/pk5pnW0FOaVP7oSpmSaG5mTecGGEL-CzKoiV9mBjpgBRpYXtprUS5Y0UcdWJlAJsRI6Hb_eOLppSXMtJCzZTrA6gOnRVhS8ZH43kDw1LySL3EQU
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/79acd63deb13a8a367ad90bef00bff6bb952e228
- https://github.com/projectdiscovery/nuclei-templates
- https://www.ibm.com/docs/en/db2/12.1.x?topic=installation-enable-disable-remote-root-login
- https://askubuntu.com/questions/27559/how-do-i-disable-remote-ssh-login-as-root-from-a-server
- https://linuxconfig.org/allow-ssh-root-login-on-ubuntu-20-04-focal-fossa-linux
- https://www.tecmint.com/disable-or-enable-ssh-root-login-and-limit-ssh-access-in-linux/
---

# linux-root-remote-login: Linux Root Remote Login Enabled - Misconfig

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pk5pnW0FOaVP7oSpmSaG5mTecGGEL-CzKoiV9mBjpgBRpYXtprUS5Y0UcdWJlAJsRI6Hb_eOLppSXMtJCzZTrA6gOnRVhS8ZH43kDw1LySL3EQU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Linux Root Remote Login
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Root remote login was enabled either through /etc/securetty or via SSH configuration.This misconfiguration increased the risk of unauthorized system access.

## PoC

```yaml
id: linux-root-remote-login

info:
  name: Linux Root Remote Login Enabled - Misconfig
  author: songyaeji
  severity: high
  description: |
    Root remote login was enabled either through /etc/securetty or via SSH configuration.This misconfiguration increased the risk of unauthorized system access.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/
  metadata:
    verified: true
  tags: local,linux,ssh,root,misconfig,kisa,compliance

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      cat /etc/securetty 2>/dev/null | grep -E 'pts/[0-9]+' || echo "no-securetty"

  - engine:
      - sh
      - bash
    source: |
      cat /etc/ssh/sshd_config 2>/dev/null | grep -E '^PermitRootLogin\s+yes' || echo "no-root-ssh"

    matchers:
      - type: word
        name: tty
        part: code_1_response
        words:
          - "pts/"

      - type: word
        name: ssh
        part: code_2_response
        words:
          - "PermitRootLogin yes"
# digest: 4a0a00473045022100d3f9e9bf332239dff21fed19b2f4e154516bd0150c3e2664a3bc8d47bdc936eb022048de72c0c6425034051202b5d63abff5701dbe0b2b6e84870cfe4760a05a4e1a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-root-remote-login-linux-root-remote-login-enabled-misconfig.yaml`](../../pocs/2025/2025_linux-root-remote-login-linux-root-remote-login-enabled-misconfig.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-root-remote-login.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/79acd63deb13a8a367ad90bef00bff6bb952e228
- https://github.com/projectdiscovery/nuclei-templates
- https://www.ibm.com/docs/en/db2/12.1.x?topic=installation-enable-disable-remote-root-login
- https://askubuntu.com/questions/27559/how-do-i-disable-remote-ssh-login-as-root-from-a-server
- https://linuxconfig.org/allow-ssh-root-login-on-ubuntu-20-04-focal-fossa-linux
- https://www.tecmint.com/disable-or-enable-ssh-root-login-and-limit-ssh-access-in-linux/
