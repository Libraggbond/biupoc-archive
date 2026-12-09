---
title: 'thinkphp-debug-detected: Thinkphp Debug Detected'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Thinkphp
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/thinkphp-debug-detected.yaml
biupoc_url: https://poc.biu.life/ti/V0_zsV_ioXWQkA-GIrLdXmhZfY7GgNZ32eP99pO_-PnKEpieAxF9A3M8eiCaWwfREjByNtTBvWY_gw
references:
- https://community.f5.com/kb/technicalarticles/thinkphp-5-x-remote-code-execution-vulnerability/283289
- https://www.exploit-db.com/exploits/46150
- https://community.fortinet.com/fortidast-51/outbreak-alert-thinkphp-remote-code-execution-vulnerability-133533
- https://www.sonicwall.com/blog/thinkphp-remote-code-execution-rce-bug-is-actively-being-exploited
- https://medium.com/@anezaneo/thinkphp-6-0-12-vulnerability-remote-code-execution-rce-d3e283f0994b
- https://www.akamai.com/blog/security/thinkphp-exploit-actively-exploited-in-the-wild
- https://topic.alibabacloud.com/a/thinkphp-debug-mode-and-logging-overview-_php-instance_8_8_20149751.html
- https://www.exploit-db.com/exploits/45978
- https://fortiguard.fortinet.com/outbreak-alert/thinkphp-rce
- https://nsfocusglobal.com/thinkphp-remote-code-execution-vulnerability-alert/
- https://www.anquanke.com/post/id/240450
- https://github.com/projectdiscovery/nuclei-templates/issues/14501
---

# thinkphp-debug-detected: Thinkphp Debug Detected

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V0_zsV_ioXWQkA-GIrLdXmhZfY7GgNZ32eP99pO_-PnKEpieAxF9A3M8eiCaWwfREjByNtTBvWY_gw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Thinkphp
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

app="ThinkPHP"

## PoC

```yaml
id: thinkphp-debug-detected

info:
  name: Thinkphp Debug Detected
  author: zan8in
  severity: info
  verified: true
  description: |-
    app="ThinkPHP"
  tags: thinkphp,debug,detect
  created: 2023/07/01

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: response.body.bcontains(b'>错误</span>') && response.body.bcontains(b'>SQL</span>') &&  response.body.bcontains(b'>调试</span>')
  r1:
    request:
      method: GET
      path: /?s=afrogThinkphpDebugTest
      follow_redirects: true
    expression: response.status == 404 && response.body.bcontains(b'HttpException') && response.body.bcontains(b'<td>THINK_PATH</td>') && response.body.bcontains(b'模块不存在:') && response.body.bcontains(b'afrogThinkphpDebugTest')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_thinkphp-debug-detected-thinkphp-debug-detected.yaml`](../../pocs/2025/2025_thinkphp-debug-detected-thinkphp-debug-detected.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/thinkphp-debug-detected.yaml
- https://community.f5.com/kb/technicalarticles/thinkphp-5-x-remote-code-execution-vulnerability/283289
- https://www.exploit-db.com/exploits/46150
- https://community.fortinet.com/fortidast-51/outbreak-alert-thinkphp-remote-code-execution-vulnerability-133533
- https://www.sonicwall.com/blog/thinkphp-remote-code-execution-rce-bug-is-actively-being-exploited
- https://medium.com/@anezaneo/thinkphp-6-0-12-vulnerability-remote-code-execution-rce-d3e283f0994b
- https://www.akamai.com/blog/security/thinkphp-exploit-actively-exploited-in-the-wild
- https://topic.alibabacloud.com/a/thinkphp-debug-mode-and-logging-overview-_php-instance_8_8_20149751.html
- https://www.exploit-db.com/exploits/45978
- https://fortiguard.fortinet.com/outbreak-alert/thinkphp-rce
- https://nsfocusglobal.com/thinkphp-remote-code-execution-vulnerability-alert/
- https://www.anquanke.com/post/id/240450
- https://github.com/projectdiscovery/nuclei-templates/issues/14501
