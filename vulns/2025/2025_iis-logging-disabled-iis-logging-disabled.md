---
title: 'iis-logging-disabled: IIS Logging Disabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: IIS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/iis/iis-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/7q_b8lkj_7b_NG14afoTP2-Z4IwhCeF5bA6NAgRB9XwoRE8LqUllXnFG-CHG-5M3FWwH2EYcR88
references:
- https://www.elastic.co/guide/en/security/current/iis-http-logging-disabled.html
- https://detection.fyi/sigmahq/sigma/windows/builtin/iis-configuration/win_iis_logging_http_disabled/
- https://serverfault.com/questions/471279/how-do-you-disable-logging-in-iis-7
- https://support.wats.com/hc/en-us/articles/207423933-Disable-IIS-Logging
- https://www.elastic.co/guide/en/security/8.19/iis-http-logging-disabled.html
- https://learn.microsoft.com/en-us/iis/manage/provisioning-and-managing-iis/configure-logging-in-iis
- https://newrelic.com/blog/log/where-are-iis-logs-located
- https://leansentry.zendesk.com/hc/en-us/articles/215901263-Turn-on-IIS-Logging-to-start-monitoring-websites
- https://knowledge.transflo.com/synergize/Content/04syn/synergize/solvprob/SYN076.htm
- https://detection.fyi/sigmahq/sigma/windows/builtin/iis-configuration/win_iis_logging_etw_disabled/
---

# iis-logging-disabled: IIS Logging Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7q_b8lkj_7b_NG14afoTP2-Z4IwhCeF5bA6NAgRB9XwoRE8LqUllXnFG-CHG-5M3FWwH2EYcR88) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：IIS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if IIS logging is disabled, which can hinder incident response.

## PoC

```yaml
id: iis-logging-disabled

info:
  name: IIS Logging Disabled
  author: pussycat0x
  severity: medium
  description: |
    Checks if IIS logging is disabled, which can hinder incident response.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/iis/
  tags: iis,windows,security,hardening,logging

file:
  - extensions:
      - all

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<configuration>"

      - type: word
        words:
          - '<logFile enabled="false"'
        negative: true
# digest: 4a0a00473045022100d14a4273f694ce9a72abdbbab913738fffa327312105e89529279ef0683b531c02204be1d741e6f58fe3cc3c572d36c0f40ae1ef420f17e1ac7d7f3655b36f896ff3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iis-logging-disabled-iis-logging-disabled.yaml`](../../pocs/2025/2025_iis-logging-disabled-iis-logging-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/iis/iis-logging-disabled.yaml
- https://www.elastic.co/guide/en/security/current/iis-http-logging-disabled.html
- https://detection.fyi/sigmahq/sigma/windows/builtin/iis-configuration/win_iis_logging_http_disabled/
- https://serverfault.com/questions/471279/how-do-you-disable-logging-in-iis-7
- https://support.wats.com/hc/en-us/articles/207423933-Disable-IIS-Logging
- https://www.elastic.co/guide/en/security/8.19/iis-http-logging-disabled.html
- https://learn.microsoft.com/en-us/iis/manage/provisioning-and-managing-iis/configure-logging-in-iis
- https://newrelic.com/blog/log/where-are-iis-logs-located
- https://leansentry.zendesk.com/hc/en-us/articles/215901263-Turn-on-IIS-Logging-to-start-monitoring-websites
- https://knowledge.transflo.com/synergize/Content/04syn/synergize/solvprob/SYN076.htm
- https://detection.fyi/sigmahq/sigma/windows/builtin/iis-configuration/win_iis_logging_etw_disabled/
