---
title: 'goahead-detected: Goahead Detected'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Goahead Detected
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/goahead-detected.yaml
biupoc_url: https://poc.biu.life/ti/pwXCy9vKZJEzmf9vlxF9Y-2gG59e2ZWMu0cSdRgluicCJJ3RAZBLLzW_8Bt2AJy0
references:
- https://www.huntress.com/threat-library/vulnerabilities/goahead-vulnerability
- https://www.invicti.com/web-application-vulnerabilities/goahead-web-server-remote-code-execution
- https://industrialcyber.co/critical-infrastructure/critical-security-flaws-found-in-goahead-web-server-deployed-across-iot-embedded-ics-devices/
- https://www.nozominetworks.com/blog/security-flaws-discovered-in-goahead-might-affect-web-servers-over-embedded-iot-devices
- https://www.embedthis.com/goahead/doc/
- https://www.cvedetails.com/vendor/1641/Goahead.html
- https://github.com/kimusan/goahead-webserver-pre-5.1.5-RCE-PoC-CVE-2021-42342-
- https://www.securityweek.com/critical-code-execution-vulnerability-found-goahead-web-server/
- https://www.reddit.com/r/videosurveillance/comments/1cgtx1k/goahead_web_server_vulnerability/
- https://www.sonicwall.com/blog/embedthis-goahead-web-server-cgi-rce
---

# goahead-detected: Goahead Detected

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pwXCy9vKZJEzmf9vlxF9Y-2gG59e2ZWMu0cSdRgluicCJJ3RAZBLLzW_8Bt2AJy0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Goahead Detected
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GoAhead是一个开源(商业许可)、简单、轻巧、功能强大、可以在多个平台运行的Web Server，多用于嵌入式系统、智能设备。其支持运行ASP、Javascript和标准的CGI程序。fofa: app="GoAhead"

## PoC

```yaml
id: goahead-detected

info:
  name: Goahead Detected
  author: zan8in
  severity: info
  description: |-
    GoAhead是一个开源(商业许可)、简单、轻巧、功能强大、可以在多个平台运行的Web Server，多用于嵌入式系统、智能设备。其支持运行ASP、Javascript和标准的CGI程序。
    fofa: app="GoAhead"
  tags: goahead,detected
  created: 2023/09/18

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: response.headers["server"].icontains('goahead')
expression: r0()
```

独立文件：[`pocs/2025/2025_goahead-detected-goahead-detected.yaml`](../../pocs/2025/2025_goahead-detected-goahead-detected.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/goahead-detected.yaml
- https://www.huntress.com/threat-library/vulnerabilities/goahead-vulnerability
- https://www.invicti.com/web-application-vulnerabilities/goahead-web-server-remote-code-execution
- https://industrialcyber.co/critical-infrastructure/critical-security-flaws-found-in-goahead-web-server-deployed-across-iot-embedded-ics-devices/
- https://www.nozominetworks.com/blog/security-flaws-discovered-in-goahead-might-affect-web-servers-over-embedded-iot-devices
- https://www.embedthis.com/goahead/doc/
- https://www.cvedetails.com/vendor/1641/Goahead.html
- https://github.com/kimusan/goahead-webserver-pre-5.1.5-RCE-PoC-CVE-2021-42342-
- https://www.securityweek.com/critical-code-execution-vulnerability-found-goahead-web-server/
- https://www.reddit.com/r/videosurveillance/comments/1cgtx1k/goahead_web_server_vulnerability/
- https://www.sonicwall.com/blog/embedthis-goahead-web-server-cgi-rce
