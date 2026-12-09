---
title: 'waf-detect: WAF Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: WAF Detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/waf-detect.yaml
biupoc_url: https://poc.biu.life/ti/H_Ct8b5Eou2Suovf6B0JDCZmupcGopgYS2Tvu-1iAA15CRBY8sQ3DDlR
references:
- https://github.com/ammarion/waf-detector
- https://github.com/Ekultek/WhatWaf
- https://nmap.org/nsedoc/scripts/http-waf-detect.html
- https://github.com/EnableSecurity/wafw00f
- https://portswigger.net/bappstore/12bef6b7607e46cf965c16f76e905a4c
- https://pentest-tools.com/information-gathering/web-application-firewall-detector
- https://barrion.io/tools/waf-checker
- https://github.com/MrpasswordTz/WAFHUNTER
- https://github.com/PAPAMICA/waf-checker
- https://www.nmmapper.com/tool/reconnaissance-tools/waf/web-application-firewall-detector/
---

# waf-detect: WAF Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H_Ct8b5Eou2Suovf6B0JDCZmupcGopgYS2Tvu-1iAA15CRBY8sQ3DDlR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：WAF Detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

WAF detection by afrog

## PoC

```yaml
id: waf-detect

info:
  name: WAF Detect
  author: zan8in
  severity: info
  verified: true
  description: |-
    WAF detection by afrog
  tags: waf,detect
  created: 2025/05/15

# from https://github.com/chainreactors/templates/blob/f9a28ba2bdac49c3670871d8800f80a873bbc4e5/fingers/http/waf.yaml
rules:
  r0:
    request:
      method: GET
      path: /
    expressions:
      - '"阿里WAF" != "" && response.raw_header.bcontains(b"acw_tc")'
      - '"360waf" != "" && (response.raw_header.ibcontains(b"WZWS-RAY")|| response.raw_header.ibcontains(b"360waf"))'
      - '"Safe3" != "" && response.raw_header.ibcontains(b"Safe3 Web Firewall")'
      - '"ArmorLogic" != "" && response.raw_header.bcontains(b"Profense")'
      - '"Safedog" != "" && response.raw_header.bcontains("Safedog")'
      - '"长亭WAF" != "" && "<!\\-\\- event_id: [0-9a-f]{32} \\-\\->".bmatches(response.body)'
      - '"SonicWALL" != "" && response.raw_header.bcontains("SonicWALL")'
      - '"IBMWAF" != "" && response.raw_header.bcontains(b"WebSEAL")'
      - '"YunsuoWAF" != "" && response.raw_header.bcontains(b"yunsuo_session")'
      - '"anzuwaf" != "" && response.raw_header.bcontains(b"AnZuWAF")'
      - '"fortiweb waf" != "" && response.raw_header.bcontains(b"FORTIWAFSID=")'
      - '"safe3waf" != "" && response.raw_header.bcontains(b"safe3waf")'
      - '"websecurity_waf" != "" && response.raw_header.bcontains(b"Websecurity: WAF")'
      - '"安全狗WAF" != "" && response.raw_header.bcontains(b"WAF/2.0")'

  r1:
    request:
      method: GET
      path: /
      follow_redirects: true
    expressions:
      - '"阿里WAF" != "" && response.raw_header.bcontains(b"acw_tc")'
      - '"360waf" != "" && (response.raw_header.ibcontains(b"WZWS-RAY")|| response.raw_header.ibcontains(b"360waf"))'
      - '"Safe3" != "" && response.raw_header.ibcontains(b"Safe3 Web Firewall")'
      - '"ArmorLogic" != "" && response.raw_header.bcontains(b"Profense")'
      - '"Safedog" != "" && response.raw_header.bcontains("Safedog")'
      - '"长亭WAF" != "" && "<!\\-\\- event_id: [0-9a-f]{32} \\-\\->".bmatches(response.body)'
      - '"SonicWALL" != "" && response.raw_header.bcontains("SonicWALL")'
      - '"IBMWAF" != "" && response.raw_header.bcontains(b"WebSEAL")'
      - '"YunsuoWAF" != "" && response.raw_header.bcontains(b"yunsuo_session")'
      - '"anzuwaf" != "" && response.raw_header.bcontains(b"AnZuWAF")'
      - '"fortiweb waf" != "" && response.raw_header.bcontains(b"FORTIWAFSID=")'
      - '"safe3waf" != "" && response.raw_header.bcontains(b"safe3waf")'
      - '"websecurity_waf" != "" && response.raw_header.bcontains(b"Websecurity: WAF")'
      - '"安全狗WAF" != "" && response.raw_header.bcontains(b"WAF/2.0")'

expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_waf-detect-waf-detect.yaml`](../../pocs/2025/2025_waf-detect-waf-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/waf-detect.yaml
- https://github.com/ammarion/waf-detector
- https://github.com/Ekultek/WhatWaf
- https://nmap.org/nsedoc/scripts/http-waf-detect.html
- https://github.com/EnableSecurity/wafw00f
- https://portswigger.net/bappstore/12bef6b7607e46cf965c16f76e905a4c
- https://pentest-tools.com/information-gathering/web-application-firewall-detector
- https://barrion.io/tools/waf-checker
- https://github.com/MrpasswordTz/WAFHUNTER
- https://github.com/PAPAMICA/waf-checker
- https://www.nmmapper.com/tool/reconnaissance-tools/waf/web-application-firewall-detector/
