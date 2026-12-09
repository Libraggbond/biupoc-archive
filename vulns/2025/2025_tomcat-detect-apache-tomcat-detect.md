---
title: 'tomcat-detect: Apache Tomcat Detect'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Apache Tomcat
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/tomcat-detect.yaml
biupoc_url: https://poc.biu.life/ti/D90oz1czGL_8AtZW9rpcCksjJd6xsUgYdANYwk-XPpaEDvvDhJNBwSs2lZRmn9Gc6SlMXQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/apache/tomcat-detect.yaml
- https://www.tenable.com/plugins/nessus/39446
- https://s4e.io/tools/tomcat-version-detection-scanner
- https://s4e.io/tools/tomcat-detection-scanner
- https://github.com/p0dalirius/ApacheTomcatScanner
- https://hackviser.com/tactics/pentesting/services/tomcat
- https://tomcat.apache.org/
- https://www.vicarius.io/vsociety/posts/cve-2025-24813-tomcat-detect-vulnerability
- https://www.ibm.com/products/instana/supported-technologies/apache-tomcat-monitoring
- https://serverfault.com/questions/918379/proper-method-for-detecting-apache-tomcat-installation-via-powershell
---

# tomcat-detect: Apache Tomcat Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D90oz1czGL_8AtZW9rpcCksjJd6xsUgYdANYwk-XPpaEDvvDhJNBwSs2lZRmn9Gc6SlMXQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apache Tomcat
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An Apache Tomcat Manager panel was discovered.fofa: app="APACHE-Tomcat"

## PoC

```yaml
id: tomcat-detect

info:
  name: Apache Tomcat Detect
  author: philippedelteil,dhiyaneshDk
  severity: info
  verified: true
  description: |-
    An Apache Tomcat Manager panel was discovered.
    fofa: app="APACHE-Tomcat"
  tags: tomcat,detect,panel
  created: 2023/10/14

set:
  randstr: randomLowercase(12)
rules:
  r0:
    request:
      method: GET
      path: /{{randstr}}
    expression: response.raw_header.bcontains(b'tomcat') || response.body.ibcontains(b'apache tomcat') ||  response.body.ibcontains(b'/manager/html') ||  response.body.ibcontains(b'/manager/status')  ||   "Apache Tomcat.*([0-9].[0-9]+.[0-9]+)".bmatches(response.body)
    extractors:
      - type: regex
        extractor:
          ext1: '"(?i)Apache Tomcat.*(?P<version>[1-9][0-9]?\\.[0-9]+\\.([0-9]+|x))".bsubmatch(response.raw)'
          version: ext1["version"]
expression: r0()
```

独立文件：[`pocs/2025/2025_tomcat-detect-apache-tomcat-detect.yaml`](../../pocs/2025/2025_tomcat-detect-apache-tomcat-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/tomcat-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/apache/tomcat-detect.yaml
- https://www.tenable.com/plugins/nessus/39446
- https://s4e.io/tools/tomcat-version-detection-scanner
- https://s4e.io/tools/tomcat-detection-scanner
- https://github.com/p0dalirius/ApacheTomcatScanner
- https://hackviser.com/tactics/pentesting/services/tomcat
- https://tomcat.apache.org/
- https://www.vicarius.io/vsociety/posts/cve-2025-24813-tomcat-detect-vulnerability
- https://www.ibm.com/products/instana/supported-technologies/apache-tomcat-monitoring
- https://serverfault.com/questions/918379/proper-method-for-detecting-apache-tomcat-installation-via-powershell
