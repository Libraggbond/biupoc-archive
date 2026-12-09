---
title: 'struts-problem-report: Apache Struts Dev Mode - Detect'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Apache Struts
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/struts-problem-report.yaml
biupoc_url: https://poc.biu.life/ti/_MaVagUcClNHP4i5ULFyQq_-px83Z7yMRUhxx26FjsQ5OhBla2VliGFwx_5NbsHpPopL5h4rc1z-Jw19HYz81EUwH6fTRqzvNg
references:
- https://struts.apache.org/core-developers/development-mode
- https://www.acunetix.com/vulnerabilities/web/struts-2-development-mode/
- https://gist.github.com/mgeeky/5ba0170a5fd0171eb91bc1fd0f2618b7
- https://isc.sans.edu/diary/30866
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/struts2-development-mode-enabled
- https://breakfix.co/posts/apache-struts2-ognl-console-and-devmode-exploitation/
- https://slcyber.io/research-center/struts-devmode-in-2025-critical-pre-auth-vulnerabilities-in-adobe-experience-manager-forms/
- https://www.rapid7.com/db/modules/exploit/multi/http/struts_dev_mode/
- https://www.invicti.com/web-application-vulnerabilities/struts-2-development-mode
- https://www.exploit-db.com/exploits/31434
- https://pentesterlab.com/glossary/struts-devmode
- https://www.tenable.com/plugins/was/112370
- http://www.3sbc.com/home/
---

# struts-problem-report: Apache Struts Dev Mode - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_MaVagUcClNHP4i5ULFyQq_-px83Z7yMRUhxx26FjsQ5OhBla2VliGFwx_5NbsHpPopL5h4rc1z-Jw19HYz81EUwH6fTRqzvNg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apache Struts
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple Apache Struts applications were detected in dev-mode.

## PoC

```yaml
id: struts-problem-report

info:
  name: Apache Struts Dev Mode - Detect
  author: dhiyaneshDK
  severity: low
  description: Multiple Apache Struts applications were detected in dev-mode.
  reference:
    - https://www.exploit-db.com/ghdb/4278
  metadata:
    max-request: 1
  tags: struts,debug,edb,exposure,apache,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Struts Problem Report</title>'

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009f86ba6024a37c0a8129d8fd360d7c1626e066b225266ce9e3b93ed039d0c3ee02202932e64fe561ebb15e59b134cc868efb13ab962ae52675fcc26030963413aa20:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_struts-problem-report-apache-struts-dev-mode-detect.yaml`](../../pocs/2025/2025_struts-problem-report-apache-struts-dev-mode-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/struts-problem-report.yaml
- https://struts.apache.org/core-developers/development-mode
- https://www.acunetix.com/vulnerabilities/web/struts-2-development-mode/
- https://gist.github.com/mgeeky/5ba0170a5fd0171eb91bc1fd0f2618b7
- https://isc.sans.edu/diary/30866
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/struts2-development-mode-enabled
- https://breakfix.co/posts/apache-struts2-ognl-console-and-devmode-exploitation/
- https://slcyber.io/research-center/struts-devmode-in-2025-critical-pre-auth-vulnerabilities-in-adobe-experience-manager-forms/
- https://www.rapid7.com/db/modules/exploit/multi/http/struts_dev_mode/
- https://www.invicti.com/web-application-vulnerabilities/struts-2-development-mode
- https://www.exploit-db.com/exploits/31434
- https://pentesterlab.com/glossary/struts-devmode
- https://www.tenable.com/plugins/was/112370
- http://www.3sbc.com/home/
