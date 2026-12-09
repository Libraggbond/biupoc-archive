---
title: 'thinkphp-detect: ThinkPHP detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: thinkphp
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/thinkphp-detect.yaml
biupoc_url: https://poc.biu.life/ti/_vdFMKNEnKj1FUHONNO8ei5Nu9dXYmgjqrZcnWMy2Wasf_sMPMdytAMm0N-G84N7jA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/thinkphp-detect.yaml
- https://www.tenable.com/plugins/nessus/155965
- https://github.com/projectdiscovery/nuclei-templates/commits?after=5461fab14e66a0bebadffbde28a6a3f35a2df8f5+34
- https://www.akamai.com/blog/security-research/2024-thinkphp-applications-exploit-1-days-dama-webshell
- https://www.fortiguard.com/outbreak-alert/thinkphp-rce
- https://blog.thinkphp.cn/869075
- https://github.com/vulhub/vulhub/blob/master/thinkphp/5-rce/README.md
- https://nsfocusglobal.com/thinkphp-remote-code-execution-vulnerability-alert/
- https://www.exploit-db.com/exploits/45978
---

# thinkphp-detect: ThinkPHP detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_vdFMKNEnKj1FUHONNO8ei5Nu9dXYmgjqrZcnWMy2Wasf_sMPMdytAMm0N-G84N7jA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：thinkphp
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa app="ThinkPHP"

## PoC

```yaml
id: thinkphp-detect

info:
  name: ThinkPHP detect
  author: zan8in
  severity: info
  verified: true
  description: |-
    fofa app="ThinkPHP"
  tags: thinkphp,detect
  created: 2023/07/01

rules:
  r0:
    request:
      method: GET
      path: /index.php?m=1
    expression: '"ThinkPHP</a><sup>([0-9]+.[0-9]+.[0-9]+)</sup>".bmatches(response.body)'
expression: r0()
```

独立文件：[`pocs/2025/2025_thinkphp-detect-thinkphp-detect.yaml`](../../pocs/2025/2025_thinkphp-detect-thinkphp-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/thinkphp-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/thinkphp-detect.yaml
- https://www.tenable.com/plugins/nessus/155965
- https://github.com/projectdiscovery/nuclei-templates/commits?after=5461fab14e66a0bebadffbde28a6a3f35a2df8f5+34
- https://www.akamai.com/blog/security-research/2024-thinkphp-applications-exploit-1-days-dama-webshell
- https://www.fortiguard.com/outbreak-alert/thinkphp-rce
- https://blog.thinkphp.cn/869075
- https://github.com/vulhub/vulhub/blob/master/thinkphp/5-rce/README.md
- https://nsfocusglobal.com/thinkphp-remote-code-execution-vulnerability-alert/
- https://www.exploit-db.com/exploits/45978
