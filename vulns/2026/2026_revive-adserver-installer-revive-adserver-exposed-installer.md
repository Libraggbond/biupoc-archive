---
title: 'revive-adserver-installer: Revive Adserver - Exposed Installer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Revive Adserver
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/revive-adserver-installer.yaml
biupoc_url: https://poc.biu.life/ti/udEQ7du6l13d41wE-_IQG8ASJ0mmutHgxXi9Ip2jx5CCbSqj8gAMMMaLLCS1ARx1DT7Wp4msOf7qsShnTFH1JQuFTXh7smI
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/revive-adserver-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23824171237
- https://cve.imfht.com/poc_detail/6d4274ec6fa89fc3d91100be9acce637a726a734?lang=en
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-xWOxnCjn
- https://www.revive-adserver.com/how-to/install/
- https://www.revive-adserver.com/download/
- https://github.com/revive-adserver/revive-adserver/
- https://www.revive-adserver.com/how-to/install-update/
- https://forum.revive-adserver.com/topic/5906-sorry-but-the-revive-adserver-installer-system-cannot-currently-be-started-detected-problem-php-version-708-or-greater-was-not-detected/
---

# revive-adserver-installer: Revive Adserver - Exposed Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/udEQ7du6l13d41wE-_IQG8ASJ0mmutHgxXi9Ip2jx5CCbSqj8gAMMMaLLCS1ARx1DT7Wp4msOf7qsShnTFH1JQuFTXh7smI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Revive Adserver
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

Detected exposed Revive Adserver installation wizard that allows unauthorized installation and configuration.

## PoC

```yaml
id: revive-adserver-installer

info:
  name: Revive Adserver - Exposed Installer
  author: DhiyaneshDk
  severity: high
  description: |
    Detected exposed Revive Adserver installation wizard that allows unauthorized installation and configuration.
  reference:
    - https://github.com/revive-adserver/revive-adserver
    - https://www.revive-adserver.com/support/installation/
    - https://documentation.revive-adserver.com/
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"Installing Revive Adserver"
  tags: misconfig,revive,adserver,exposure,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}/www/admin/install.php?action=welcome"
      - "{{BaseURL}}/admin/install.php?action=welcome"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Installing Revive Adserver"
          - "installer"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022064379876335f04e0e1b889c92e4b5046c337eebfae79faa3dad7bf416e1dbb7a02204c709c84635efa9c1cd57542a414678b4996612d5a4751e051ed9e174a572788:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_revive-adserver-installer-revive-adserver-exposed-installer.yaml`](../../pocs/2026/2026_revive-adserver-installer-revive-adserver-exposed-installer.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/revive-adserver-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23824171237
- https://cve.imfht.com/poc_detail/6d4274ec6fa89fc3d91100be9acce637a726a734?lang=en
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-xWOxnCjn
- https://www.revive-adserver.com/how-to/install/
- https://www.revive-adserver.com/download/
- https://github.com/revive-adserver/revive-adserver/
- https://www.revive-adserver.com/how-to/install-update/
- https://forum.revive-adserver.com/topic/5906-sorry-but-the-revive-adserver-installer-system-cannot-currently-be-started-detected-problem-php-version-708-or-greater-was-not-detected/
