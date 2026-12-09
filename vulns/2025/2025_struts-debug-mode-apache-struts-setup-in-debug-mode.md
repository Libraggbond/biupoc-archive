---
title: 'struts-debug-mode: Apache Struts setup in Debug-Mode'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Apache Struts
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/struts-debug-mode.yaml
biupoc_url: https://poc.biu.life/ti/tfUPLQ2ae8Y1Rc7BW4Ezu1lyP722ak-jttYYOJilLLV560JLkQhNHOMKZyKoRGS9uvtzb4P6mWB0jaZNzWUkf13t6zUE
references:
- https://struts.apache.org/getting-started/debugging-struts
- https://struts.apache.org/core-developers/debugging
- https://struts.apache.org/core-developers/development-mode
- https://stackoverflow.com/questions/5203044/debugging-in-struts-application
- https://gist.github.com/mgeeky/5ba0170a5fd0171eb91bc1fd0f2618b7
- https://www.akto.io/test/struts-debug-mode-enabled
- https://pankajupadhyay.in/tag/struts-devmode/
- https://breakfix.co/posts/apache-struts2-ognl-console-and-devmode-exploitation/
- https://www.invicti.com/web-application-vulnerabilities/struts-2-development-mode
- https://janeshs.wordpress.com/2020/05/17/debugging-struts-2/
---

# struts-debug-mode: Apache Struts setup in Debug-Mode

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tfUPLQ2ae8Y1Rc7BW4Ezu1lyP722ak-jttYYOJilLLV560JLkQhNHOMKZyKoRGS9uvtzb4P6mWB0jaZNzWUkf13t6zUE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apache Struts
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Struts debug mode is enabled.

## PoC

```yaml
id: struts-debug-mode

info:
  name: Apache Struts setup in Debug-Mode
  author: pdteam
  severity: low
  description: Apache Struts debug mode is enabled.
  metadata:
    max-request: 1
  tags: logs,struts,apache,exposure,setup,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers:
      - type: word
        words:
          - "<debug>"
          - "<struts.actionMapping>"
        condition: and
# digest: 4a0a00473045022100a74dc63fe30b231aae668379337f41cc93151e152927a6d3f322f6232002d9eb022010d658651d0322b55388475445565827387ed56769f0ed0a692c9f773090bdc6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_struts-debug-mode-apache-struts-setup-in-debug-mode.yaml`](../../pocs/2025/2025_struts-debug-mode-apache-struts-setup-in-debug-mode.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/struts-debug-mode.yaml
- https://struts.apache.org/getting-started/debugging-struts
- https://struts.apache.org/core-developers/debugging
- https://struts.apache.org/core-developers/development-mode
- https://stackoverflow.com/questions/5203044/debugging-in-struts-application
- https://gist.github.com/mgeeky/5ba0170a5fd0171eb91bc1fd0f2618b7
- https://www.akto.io/test/struts-debug-mode-enabled
- https://pankajupadhyay.in/tag/struts-devmode/
- https://breakfix.co/posts/apache-struts2-ognl-console-and-devmode-exploitation/
- https://www.invicti.com/web-application-vulnerabilities/struts-2-development-mode
- https://janeshs.wordpress.com/2020/05/17/debugging-struts-2/
